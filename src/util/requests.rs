use pyo3::prelude::*;
use serde::Serialize;
use serde_json::{Map, Value};

#[derive(Debug, Clone, Serialize)]
pub struct SendMessage {
    pub chat_id: Value,
    pub text: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub parse_mode: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub disable_notification: Option<bool>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub protect_content: Option<bool>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub reply_markup: Option<Value>,
}

#[derive(Debug, Clone, Serialize)]
pub struct GetUpdates {
    #[serde(skip_serializing_if = "Option::is_none")]
    pub offset: Option<i64>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub limit: Option<u8>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub timeout: Option<u64>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub allowed_updates: Option<Vec<String>>,
}

#[pyclass(module = "purge", frozen, skip_from_py_object)]
#[derive(Debug, Clone)]
pub struct Request {
    pub method: String,
    pub payload: Value,
    pub files: Vec<(String, String, Vec<u8>)>,
}

#[pymethods]
impl Request {
    #[new]
    #[pyo3(signature = (method, payload=None, files=None))]
    fn new(
        method: String,
        payload: Option<Bound<'_, PyAny>>,
        files: Option<Vec<(String, String, Vec<u8>)>>,
    ) -> PyResult<Self> {
        Ok(Self {
            method,
            files: files.unwrap_or_default(),
            payload: match payload {
                Some(value) => crate::util::serialization::py_to_json(&value)?,
                None => Value::Object(Map::new()),
            },
        })
    }

    #[getter]
    fn method(&self) -> &str {
        &self.method
    }

    fn to_dict(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        crate::util::serialization::json_to_py(py, &self.payload)
    }
}

pub fn register(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Request>()?;
    Ok(())
}
