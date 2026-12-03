use pyo3::exceptions::PyAttributeError;
use pyo3::prelude::*;
use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};
use std::sync::Arc;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct User {
    pub id: i64,
    pub is_bot: bool,
    pub first_name: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub last_name: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub username: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub language_code: Option<String>,
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Chat {
    pub id: i64,
    #[serde(rename = "type")]
    pub kind: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub title: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub username: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub first_name: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub last_name: Option<String>,
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Message {
    pub message_id: i64,
    pub date: i64,
    pub chat: Chat,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub from: Option<User>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub text: Option<String>,
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Update {
    pub update_id: i64,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub message: Option<Message>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub edited_message: Option<Message>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub channel_post: Option<Message>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub callback_query: Option<Value>,
    #[serde(flatten)]
    pub extra: Map<String, Value>,
}

#[pyclass(module = "purge", frozen, skip_from_py_object)]
#[derive(Debug, Clone)]
pub struct TelegramObject {
    pub(crate) value: Arc<Value>,
}

impl TelegramObject {
    pub fn new(value: Value) -> Self {
        Self {
            value: Arc::new(value),
        }
    }
}

#[pymethods]
impl TelegramObject {
    fn __getattr__(&self, py: Python<'_>, name: &str) -> PyResult<Py<PyAny>> {
        match self.value.get(name) {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Err(PyAttributeError::new_err(format!(
                "no such telegram field: {name}"
            ))),
        }
    }

    fn __getitem__(&self, py: Python<'_>, key: &str) -> PyResult<Py<PyAny>> {
        self.__getattr__(py, key)
    }

    fn get(&self, py: Python<'_>, key: &str, default: Option<Py<PyAny>>) -> PyResult<Py<PyAny>> {
        match self.value.get(key) {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Ok(default.unwrap_or_else(|| py.None())),
        }
    }

    fn to_dict(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        crate::util::serialization::json_to_py(py, &self.value)
    }

    fn __repr__(&self) -> String {
        format!("TelegramObject({})", self.value)
    }
}

#[pyclass(module = "purge", frozen, skip_from_py_object)]
#[derive(Debug, Clone)]
pub struct PyUser(pub(crate) User);

#[pymethods]
impl PyUser {
    fn __getattr__(&self, py: Python<'_>, name: &str) -> PyResult<Py<PyAny>> {
        match self.0.extra.get(name) {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Err(PyAttributeError::new_err(format!(
                "no such telegram field: {name}"
            ))),
        }
    }

    #[getter]
    fn id(&self) -> i64 {
        self.0.id
    }
    #[getter]
    fn is_bot(&self) -> bool {
        self.0.is_bot
    }
    #[getter]
    fn first_name(&self) -> &str {
        &self.0.first_name
    }
    #[getter]
    fn last_name(&self) -> Option<&str> {
        self.0.last_name.as_deref()
    }
    #[getter]
    fn username(&self) -> Option<&str> {
        self.0.username.as_deref()
    }
    fn to_dict(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        let value = serde_json::to_value(&self.0)
            .map_err(|err| crate::errors::DecodeError::new_err(err.to_string()))?;
        crate::util::serialization::json_to_py(py, &value)
    }
    fn __repr__(&self) -> String {
        format!("User(id={}, is_bot={})", self.0.id, self.0.is_bot)
    }
}

#[pyclass(module = "purge", frozen, skip_from_py_object)]
#[derive(Debug, Clone)]
pub struct PyChat(pub(crate) Chat);

#[pymethods]
impl PyChat {
    fn __getattr__(&self, py: Python<'_>, name: &str) -> PyResult<Py<PyAny>> {
        match self.0.extra.get(name) {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Err(PyAttributeError::new_err(format!(
                "no such telegram field: {name}"
            ))),
        }
    }

    #[getter]
    fn id(&self) -> i64 {
        self.0.id
    }
    #[getter]
    #[pyo3(name = "type")]
    fn kind(&self) -> &str {
        &self.0.kind
    }
    #[getter]
    fn title(&self) -> Option<&str> {
        self.0.title.as_deref()
    }
    #[getter]
    fn username(&self) -> Option<&str> {
        self.0.username.as_deref()
    }
    fn to_dict(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        let value = serde_json::to_value(&self.0)
            .map_err(|err| crate::errors::DecodeError::new_err(err.to_string()))?;
        crate::util::serialization::json_to_py(py, &value)
    }
    fn __repr__(&self) -> String {
        format!("Chat(id={}, type={:?})", self.0.id, self.0.kind)
    }
}

#[pyclass(module = "purge", frozen, skip_from_py_object)]
#[derive(Debug, Clone)]
pub struct PyMessage(pub(crate) Message);

#[pymethods]
impl PyMessage {
    fn __getattr__(&self, py: Python<'_>, name: &str) -> PyResult<Py<PyAny>> {
        match self.0.extra.get(name) {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Err(PyAttributeError::new_err(format!(
                "no such telegram field: {name}"
            ))),
        }
    }

    #[getter]
    fn message_id(&self) -> i64 {
        self.0.message_id
    }
    #[getter]
    fn date(&self) -> i64 {
        self.0.date
    }
    #[getter]
    fn chat(&self) -> PyChat {
        PyChat(self.0.chat.clone())
    }
    #[getter]
    fn from_user(&self) -> Option<PyUser> {
        self.0.from.clone().map(PyUser)
    }
    #[getter]
    fn text(&self) -> Option<&str> {
        self.0.text.as_deref()
    }
    fn to_dict(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        let value = serde_json::to_value(&self.0)
            .map_err(|err| crate::errors::DecodeError::new_err(err.to_string()))?;
        crate::util::serialization::json_to_py(py, &value)
    }
    fn __repr__(&self) -> String {
        format!("Message(message_id={})", self.0.message_id)
    }
}

#[pyclass(module = "purge", frozen, skip_from_py_object)]
#[derive(Debug, Clone)]
pub struct PyUpdate(pub(crate) Update);

#[pymethods]
impl PyUpdate {
    fn __getattr__(&self, py: Python<'_>, name: &str) -> PyResult<Py<PyAny>> {
        match self.0.extra.get(name) {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Err(PyAttributeError::new_err(format!(
                "no such telegram field: {name}"
            ))),
        }
    }

    #[getter]
    fn update_id(&self) -> i64 {
        self.0.update_id
    }
    #[getter]
    fn message(&self) -> Option<PyMessage> {
        self.0.message.clone().map(PyMessage)
    }
    #[getter]
    fn edited_message(&self) -> Option<PyMessage> {
        self.0.edited_message.clone().map(PyMessage)
    }
    #[getter]
    fn callback_query(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        match &self.0.callback_query {
            Some(value) => crate::util::serialization::json_to_py(py, value),
            None => Ok(py.None()),
        }
    }
    #[getter]
    fn channel_post(&self) -> Option<PyMessage> {
        self.0.channel_post.clone().map(PyMessage)
    }
    fn to_dict(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        let value = serde_json::to_value(&self.0)
            .map_err(|err| crate::errors::DecodeError::new_err(err.to_string()))?;
        crate::util::serialization::json_to_py(py, &value)
    }
    fn __repr__(&self) -> String {
        format!("Update(update_id={})", self.0.update_id)
    }
}

pub fn message_text(update: &Update) -> Option<&str> {
    update
        .message
        .as_ref()
        .and_then(|message| message.text.as_deref())
}

pub fn register(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<TelegramObject>()?;
    m.add_class::<PyUser>()?;
    m.add_class::<PyChat>()?;
    m.add_class::<PyMessage>()?;
    m.add_class::<PyUpdate>()?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn preserves_unknown_fields_at_every_level() {
        let input = serde_json::json!({
            "update_id": 1, "new_update": {"value": 1},
            "message": {"message_id": 2, "date": 3, "photo": [1],
                "chat": {"id": 4, "type": "private", "extra_chat": true},
                "from": {"id": 5, "is_bot": false, "first_name": "A", "extra_user": 7}}
        });
        let update: Update = serde_json::from_value(input).unwrap();
        let output = serde_json::to_value(update).unwrap();
        assert_eq!(output["new_update"]["value"], 1);
        assert_eq!(output["message"]["photo"][0], 1);
        assert_eq!(output["message"]["chat"]["extra_chat"], true);
        assert_eq!(output["message"]["from"]["extra_user"], 7);
    }
}
