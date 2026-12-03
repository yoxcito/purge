use pyo3::prelude::*;

#[pyclass(module = "purge", eq, eq_int, from_py_object)]
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ParseMode {
    Markdown,
    MarkdownV2,
    HTML,
}

impl ParseMode {
    pub fn as_api_str(self) -> &'static str {
        match self {
            Self::Markdown => "Markdown",
            Self::MarkdownV2 => "MarkdownV2",
            Self::HTML => "HTML",
        }
    }
}

#[pymethods]
impl ParseMode {
    fn __str__(&self) -> &'static str {
        self.as_api_str()
    }
}

pub fn parse_mode(value: Option<Bound<'_, PyAny>>) -> PyResult<Option<String>> {
    let Some(value) = value else {
        return Ok(None);
    };
    if value.is_none() {
        return Ok(None);
    }
    if let Ok(mode) = value.extract::<ParseMode>() {
        return Ok(Some(mode.as_api_str().to_owned()));
    }
    value.extract::<String>().map(Some)
}

pub fn register(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<ParseMode>()?;
    Ok(())
}
