use crate::util::objects::{Update, message_text};
use pyo3::prelude::*;
use std::sync::Arc;

#[derive(Clone)]
enum FilterKind {
    Any,
    NewMessage,
    CallbackQuery,
    EditedMessage,
    Command(String),
    Prefix(Arc<[String]>),
    TextContains(String),
    And(Arc<FilterExpr>, Arc<FilterExpr>),
    Or(Arc<FilterExpr>, Arc<FilterExpr>),
    Not(Arc<FilterExpr>),
}

#[derive(Clone)]
pub struct FilterExpr {
    kind: FilterKind,
}

impl FilterExpr {
    pub fn new_message() -> Self {
        Self {
            kind: FilterKind::NewMessage,
        }
    }

    fn matches(&self, update: &Update) -> bool {
        match &self.kind {
            FilterKind::Any => true,
            FilterKind::NewMessage => update.message.is_some(),
            FilterKind::CallbackQuery => update.callback_query.is_some(),
            FilterKind::EditedMessage => update.edited_message.is_some(),
            FilterKind::Command(command) => message_text(update)
                .and_then(|text| text.split_whitespace().next())
                .is_some_and(|head| {
                    head.trim_start_matches(|ch: char| !ch.is_alphanumeric())
                        .split('@')
                        .next()
                        .is_some_and(|actual| actual == command)
                }),
            FilterKind::Prefix(prefixes) => message_text(update).is_some_and(|text| {
                prefixes
                    .iter()
                    .any(|prefix| text.starts_with(prefix.as_str()))
            }),
            FilterKind::TextContains(needle) => {
                message_text(update).is_some_and(|text| text.contains(needle))
            }
            FilterKind::And(left, right) => left.matches(update) && right.matches(update),
            FilterKind::Or(left, right) => left.matches(update) || right.matches(update),
            FilterKind::Not(inner) => !inner.matches(update),
        }
    }
}

#[pyclass(module = "purge", name = "Filter", frozen, skip_from_py_object)]
#[derive(Clone)]
pub struct PyFilter {
    pub(crate) expr: Arc<FilterExpr>,
}

impl PyFilter {
    pub fn new(expr: FilterExpr) -> Self {
        Self {
            expr: Arc::new(expr),
        }
    }

    pub fn any() -> Self {
        Self::new(FilterExpr {
            kind: FilterKind::Any,
        })
    }

    pub fn matches(&self, update: &Update) -> bool {
        self.expr.matches(update)
    }
}

#[pymethods]
impl PyFilter {
    fn __and__(&self, rhs: &PyFilter) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::And(self.expr.clone(), rhs.expr.clone()),
        })
    }

    fn __or__(&self, rhs: &PyFilter) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::Or(self.expr.clone(), rhs.expr.clone()),
        })
    }

    fn __invert__(&self) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::Not(self.expr.clone()),
        })
    }

    fn __repr__(&self) -> &'static str {
        "Filter(...)"
    }
}

#[pyclass(module = "purge", name = "filter", frozen, skip_from_py_object)]
#[derive(Clone, Copy)]
pub struct FilterFactory;

#[pymethods]
impl FilterFactory {
    fn any(&self) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::Any,
        })
    }

    fn new_message(&self) -> PyFilter {
        PyFilter::new(FilterExpr::new_message())
    }

    fn callback_query(&self) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::CallbackQuery,
        })
    }

    fn edited_message(&self) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::EditedMessage,
        })
    }

    fn command(&self, command: &str) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::Command(command.trim_start_matches('/').to_owned()),
        })
    }

    fn prefix(&self, prefixes: Vec<String>) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::Prefix(prefixes.into()),
        })
    }

    fn text_contains(&self, needle: &str) -> PyFilter {
        PyFilter::new(FilterExpr {
            kind: FilterKind::TextContains(needle.to_owned()),
        })
    }
}

pub fn register(py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<PyFilter>()?;
    m.add_class::<FilterFactory>()?;
    m.add("filter", Py::new(py, FilterFactory)?)?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::util::objects::{Chat, Message};

    fn update(text: &str) -> Update {
        Update {
            update_id: 1,
            message: Some(Message {
                message_id: 10,
                date: 100,
                chat: Chat {
                    id: 99,
                    kind: "private".into(),
                    title: None,
                    username: None,
                    first_name: Some("Ada".into()),
                    last_name: None,
                    extra: Default::default(),
                },
                from: None,
                text: Some(text.into()),
                extra: Default::default(),
            }),
            edited_message: None,
            channel_post: None,
            callback_query: None,
            extra: Default::default(),
        }
    }

    #[test]
    fn command_filter_accepts_custom_prefixes_when_combined() {
        let command = PyFilter::new(FilterExpr {
            kind: FilterKind::Command("start".into()),
        });
        let prefix = PyFilter::new(FilterExpr {
            kind: FilterKind::Prefix(vec!["!".into(), ".".into()].into()),
        });
        assert!((command.__and__(&prefix)).matches(&update("!start now")));
        assert!((command.__and__(&prefix)).matches(&update(".start")));
        assert!(!(command.__and__(&prefix)).matches(&update("/start")));
    }

    #[test]
    fn filters_update_kinds() {
        let mut event = update("hello");
        let callback = PyFilter::new(FilterExpr {
            kind: FilterKind::CallbackQuery,
        });
        let edited = PyFilter::new(FilterExpr {
            kind: FilterKind::EditedMessage,
        });
        assert!(!callback.matches(&event));
        assert!(!edited.matches(&event));
        event.callback_query = Some(serde_json::json!({"id": "1"}));
        event.edited_message = event.message.take();
        assert!(callback.matches(&event));
        assert!(edited.matches(&event));
    }

    #[test]
    fn command_filter_accepts_default_slash_command() {
        let command = PyFilter::new(FilterExpr {
            kind: FilterKind::Command("start".into()),
        });
        assert!(command.matches(&update("/start@my_bot")));
    }
}
