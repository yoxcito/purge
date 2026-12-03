use crate::errors::{Error, Result};
use crate::util::filters::{FilterExpr, PyFilter};
use crate::util::objects::{Message, PyMessage, PyUpdate, PyUser, Update, User};
use crate::util::requests::{GetUpdates, Request, SendMessage};
use crate::util::responses::ApiResponse;
use pyo3::exceptions::{PyRuntimeError, PyValueError};
use pyo3::prelude::*;
use serde::Serialize;
use serde_json::{Map, Value};
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::{Arc, RwLock};
use std::time::Duration;

#[derive(Clone)]
pub struct Client {
    inner: Arc<ClientInner>,
}

pub struct ClientInner {
    http: reqwest::Client,
    token: String,
    api_url: String,
    timeout: Duration,
}

impl Client {
    pub fn new(token: String, api_url: String, timeout: Duration) -> Result<Self> {
        let http = reqwest::Client::builder()
            .timeout(timeout)
            .pool_idle_timeout(Duration::from_secs(90))
            .tcp_nodelay(true)
            .build()?;
        Ok(Self {
            inner: Arc::new(ClientInner {
                http,
                token,
                api_url,
                timeout,
            }),
        })
    }

    pub async fn call<T: Serialize + ?Sized>(&self, method: &str, payload: &T) -> Result<Value> {
        self.inner.call(method, payload, None, &[]).await
    }
    pub async fn get_updates(&self, payload: &GetUpdates) -> Result<Value> {
        let timeout = self
            .inner
            .timeout
            .saturating_add(Duration::from_secs(payload.timeout.unwrap_or(0)));
        self.inner
            .call("getUpdates", payload, Some(timeout), &[])
            .await
    }
}

impl ClientInner {
    async fn call<T: Serialize + ?Sized>(
        &self,
        method: &str,
        payload: &T,
        timeout: Option<Duration>,
        files: &[(String, String, Vec<u8>)],
    ) -> Result<Value> {
        let url = format!(
            "{}/bot{}/{}",
            self.api_url.trim_end_matches('/'),
            self.token,
            method
        );
        let mut request = self.http.post(url);
        if files.is_empty() {
            request = request.json(payload);
        } else {
            let value = serde_json::to_value(payload).map_err(Error::Decode)?;
            let fields = value
                .as_object()
                .ok_or_else(|| Error::Python("multipart payload must be an object".into()))?;
            let mut form = reqwest::multipart::Form::new();
            for (key, value) in fields {
                let text = match value {
                    Value::String(text) => text.clone(),
                    _ => value.to_string(),
                };
                form = form.text(key.clone(), text);
            }
            for (name, filename, bytes) in files {
                let part =
                    reqwest::multipart::Part::bytes(bytes.clone()).file_name(filename.clone());
                form = form.part(name.clone(), part);
            }
            request = request.multipart(form);
        }
        if let Some(timeout) = timeout {
            request = request.timeout(timeout);
        }
        let response = request.send().await?;
        let bytes = response.bytes().await?;
        let api_response: ApiResponse<Value> = serde_json::from_slice(&bytes)?;
        api_response.into_result()
    }
}

struct Handler {
    filter: PyFilter,
    callback: Py<PyAny>,
}

#[pyclass(module = "purge")]
pub struct Bot {
    client: Client,
    handlers: Arc<RwLock<Vec<Handler>>>,
    stop: Arc<AtomicBool>,
}

#[pymethods]
impl Bot {
    #[new]
    #[pyo3(signature = (token, *, api_url = "https://api.telegram.org".to_owned(), request_timeout = 30.0))]
    fn new(token: String, api_url: String, request_timeout: f64) -> PyResult<Self> {
        let timeout = Duration::try_from_secs_f64(request_timeout)
            .ok()
            .filter(|timeout| !timeout.is_zero())
            .ok_or_else(|| {
                PyValueError::new_err("request_timeout must be finite and greater than zero")
            })?;
        Ok(Self {
            client: Client::new(token, api_url, timeout)?,
            handlers: Arc::new(RwLock::new(Vec::new())),
            stop: Arc::new(AtomicBool::new(false)),
        })
    }

    #[pyo3(signature = (chat_id, text, *, parse_mode=None, disable_notification=None, protect_content=None, reply_markup=None))]
    fn send_message(
        &self,
        py: Python<'_>,
        chat_id: Bound<'_, PyAny>,
        text: String,
        parse_mode: Option<Bound<'_, PyAny>>,
        disable_notification: Option<bool>,
        protect_content: Option<bool>,
        reply_markup: Option<Bound<'_, PyAny>>,
    ) -> PyResult<Py<PyAny>> {
        let client = self.client.clone();
        let payload = SendMessage {
            chat_id: crate::util::serialization::py_to_json(&chat_id)?,
            text,
            parse_mode: crate::enums::parse_mode(parse_mode)?,
            disable_notification,
            protect_content,
            reply_markup: reply_markup
                .map(|value| crate::util::serialization::py_to_json(&value))
                .transpose()?,
        };
        future_to_py(py, async move {
            let value = client.call("sendMessage", &payload).await?;
            let message: Message = serde_json::from_value(value).map_err(Error::Decode)?;
            Python::attach(|py| Py::new(py, PyMessage(message)).map(|obj| obj.into_any()))
        })
    }

    fn get_me(&self, py: Python<'_>) -> PyResult<Py<PyAny>> {
        let client = self.client.clone();
        future_to_py(py, async move {
            let payload = Map::<String, Value>::new();
            let value = client.call("getMe", &payload).await?;
            let user: User = serde_json::from_value(value).map_err(Error::Decode)?;
            Python::attach(|py| Py::new(py, PyUser(user)).map(|obj| obj.into_any()))
        })
    }

    #[pyo3(signature = (*, offset=None, limit=None, timeout=30, allowed_updates=None))]
    fn get_updates(
        &self,
        py: Python<'_>,
        offset: Option<i64>,
        limit: Option<u8>,
        timeout: u64,
        allowed_updates: Option<Vec<String>>,
    ) -> PyResult<Py<PyAny>> {
        let client = self.client.clone();
        let payload = GetUpdates {
            offset,
            limit,
            timeout: Some(timeout),
            allowed_updates,
        };
        future_to_py(py, async move {
            let value = client.get_updates(&payload).await?;
            let updates: Vec<Update> = serde_json::from_value(value).map_err(Error::Decode)?;
            Python::attach(|py| {
                let list = pyo3::types::PyList::empty(py);
                for update in updates {
                    list.append(Py::new(py, PyUpdate(update))?)?;
                }
                Ok(list.unbind().into())
            })
        })
    }

    fn request(&self, py: Python<'_>, request: &Request) -> PyResult<Py<PyAny>> {
        let client = self.client.clone();
        let method = request.method.clone();
        let payload = request.payload.clone();
        let files = request.files.clone();
        future_to_py(py, async move {
            let value = client.inner.call(&method, &payload, None, &files).await?;
            Python::attach(|py| crate::util::serialization::json_to_py(py, &value))
        })
    }

    fn feed_update(&self, py: Python<'_>, data: Bound<'_, PyAny>) -> PyResult<Py<PyAny>> {
        let value = crate::util::serialization::py_to_json(&data)?;
        let update: Update = serde_json::from_value(value)
            .map_err(|err| PyValueError::new_err(format!("invalid update: {err}")))?;
        let handlers = self.handlers.clone();
        future_to_py(py, async move {
            dispatch_update(&handlers, update).await?;
            Python::attach(|py| Ok(py.None()))
        })
    }

    #[pyo3(signature = (event_filter=None))]
    fn new_message(&self, event_filter: Option<&PyFilter>) -> HandlerDecorator {
        let filter = event_filter
            .cloned()
            .unwrap_or_else(|| PyFilter::new(FilterExpr::new_message()));
        HandlerDecorator {
            handlers: self.handlers.clone(),
            filter,
        }
    }

    #[pyo3(signature = (event_filter=None))]
    fn on_update(&self, event_filter: Option<&PyFilter>) -> HandlerDecorator {
        HandlerDecorator {
            handlers: self.handlers.clone(),
            filter: event_filter.cloned().unwrap_or_else(PyFilter::any),
        }
    }

    fn stop(&self) {
        self.stop.store(true, Ordering::Relaxed);
    }

    #[pyo3(signature = (*, timeout=30, allowed_updates=None))]
    fn run_polling(
        &self,
        py: Python<'_>,
        timeout: u64,
        allowed_updates: Option<Vec<String>>,
    ) -> PyResult<Py<PyAny>> {
        self.stop.store(false, Ordering::Relaxed);
        let client = self.client.clone();
        let handlers = self.handlers.clone();
        let stop = self.stop.clone();
        future_to_py(py, async move {
            let mut offset = None;
            while !stop.load(Ordering::Relaxed) {
                let payload = GetUpdates {
                    offset,
                    limit: Some(100),
                    timeout: Some(timeout),
                    allowed_updates: allowed_updates.clone(),
                };
                let value = client.get_updates(&payload).await?;
                let updates: Vec<Update> = serde_json::from_value(value).map_err(Error::Decode)?;
                for update in updates {
                    offset = Some(update.update_id + 1);
                    dispatch_update(&handlers, update).await?;
                }
            }
            Python::attach(|py| Ok(py.None()))
        })
    }
}

#[pyclass(module = "purge")]
pub struct HandlerDecorator {
    handlers: Arc<RwLock<Vec<Handler>>>,
    filter: PyFilter,
}

#[pymethods]
impl HandlerDecorator {
    fn __call__(&self, py: Python<'_>, callback: Py<PyAny>) -> PyResult<Py<PyAny>> {
        let mut handlers = self
            .handlers
            .write()
            .map_err(|_| PyRuntimeError::new_err("handler registry lock is poisoned"))?;
        handlers.push(Handler {
            filter: self.filter.clone(),
            callback: callback.clone_ref(py),
        });
        Ok(callback)
    }
}

async fn dispatch_update(handlers: &Arc<RwLock<Vec<Handler>>>, update: Update) -> Result<()> {
    let matched = {
        let handlers = handlers
            .read()
            .map_err(|_| Error::Python("handler registry lock is poisoned".into()))?;
        handlers
            .iter()
            .filter(|handler| handler.filter.matches(&update))
            .map(|handler| Python::attach(|py| handler.callback.clone_ref(py)))
            .collect::<Vec<_>>()
    };

    if matched.is_empty() {
        return Ok(());
    }

    let results: Vec<(Py<PyAny>, bool)> =
        Python::attach(|py| -> PyResult<Vec<(Py<PyAny>, bool)>> {
            let update_obj = Py::new(py, PyUpdate(update))?;
            let mut results = Vec::new();
            for callback in &matched {
                let result = callback.call1(py, (update_obj.clone_ref(py),))?;
                let is_awaitable = result.bind(py).hasattr("__await__")?;
                results.push((result, is_awaitable));
            }
            Ok(results)
        })
        .map_err(|err| Error::Python(err.to_string()))?;

    for (result, is_awaitable) in results {
        if is_awaitable {
            let future = Python::attach(|py| {
                pyo3_async_runtimes::tokio::into_future(result.bind(py).clone())
            })
            .map_err(|err| Error::Python(err.to_string()))?;
            future.await.map_err(|err| Error::Python(err.to_string()))?;
        }
    }

    Ok(())
}

fn future_to_py<F>(py: Python<'_>, future: F) -> PyResult<Py<PyAny>>
where
    F: std::future::Future<Output = PyResult<Py<PyAny>>> + Send + 'static,
{
    pyo3_async_runtimes::tokio::future_into_py(py, future).map(|obj| obj.unbind())
}

pub fn register(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Bot>()?;
    m.add_class::<HandlerDecorator>()?;
    Ok(())
}
