use pyo3::exceptions::PyRuntimeError;
use pyo3::prelude::*;
use pyo3::types::{PyDict, PyDictMethods};
use std::collections::HashMap;
use std::sync::{Arc, Mutex};

type Key = (i64, i64);
#[derive(Default)]
struct Entry {
    state: Option<String>,
    data: Option<Py<PyDict>>,
}

#[pyclass(module = "purge", name = "MemoryStorage")]
pub struct MemoryStorage {
    entries: Arc<Mutex<HashMap<Key, Entry>>>,
}

#[pymethods]
impl MemoryStorage {
    #[new]
    fn new() -> Self {
        Self {
            entries: Arc::new(Mutex::new(HashMap::new())),
        }
    }

    fn get_state(&self, py: Python<'_>, key: Key) -> PyResult<Py<PyAny>> {
        let entries = self.entries.clone();
        pyo3_async_runtimes::tokio::future_into_py(py, async move {
            let state = entries
                .lock()
                .map_err(|_| PyRuntimeError::new_err("storage lock poisoned"))?
                .get(&key)
                .and_then(|entry| entry.state.clone());
            Python::attach(|py| Ok(state.into_pyobject(py)?.into_any().unbind()))
        })
        .map(|future| future.unbind())
    }

    fn set_state(&self, py: Python<'_>, key: Key, state: Option<String>) -> PyResult<Py<PyAny>> {
        let entries = self.entries.clone();
        pyo3_async_runtimes::tokio::future_into_py(py, async move {
            let mut entries = entries
                .lock()
                .map_err(|_| PyRuntimeError::new_err("storage lock poisoned"))?;
            if state.is_some() {
                entries.entry(key).or_default().state = state;
            } else if let Some(entry) = entries.get_mut(&key) {
                entry.state = None;
            }
            Python::attach(|py| Ok(py.None()))
        })
        .map(|future| future.unbind())
    }

    fn get_data(&self, py: Python<'_>, key: Key) -> PyResult<Py<PyAny>> {
        let entries = self.entries.clone();
        pyo3_async_runtimes::tokio::future_into_py(py, async move {
            Python::attach(|py| {
                let entries = entries
                    .lock()
                    .map_err(|_| PyRuntimeError::new_err("storage lock poisoned"))?;
                let data = match entries.get(&key).and_then(|entry| entry.data.as_ref()) {
                    Some(data) => data.bind(py).copy()?,
                    None => PyDict::new(py),
                };
                Ok(data.into_any().unbind())
            })
        })
        .map(|future| future.unbind())
    }

    fn set_data(&self, py: Python<'_>, key: Key, data: &Bound<'_, PyDict>) -> PyResult<Py<PyAny>> {
        let data = data.copy()?.unbind();
        let entries = self.entries.clone();
        pyo3_async_runtimes::tokio::future_into_py(py, async move {
            entries
                .lock()
                .map_err(|_| PyRuntimeError::new_err("storage lock poisoned"))?
                .entry(key)
                .or_default()
                .data = Some(data);
            Python::attach(|py| Ok(py.None()))
        })
        .map(|future| future.unbind())
    }

    fn update_data(
        &self,
        py: Python<'_>,
        key: Key,
        data: &Bound<'_, PyDict>,
    ) -> PyResult<Py<PyAny>> {
        let data = data.copy()?.unbind();
        let entries = self.entries.clone();
        pyo3_async_runtimes::tokio::future_into_py(py, async move {
            Python::attach(|py| {
                let mut entries = entries
                    .lock()
                    .map_err(|_| PyRuntimeError::new_err("storage lock poisoned"))?;
                let entry = entries.entry(key).or_default();
                let current = entry
                    .data
                    .get_or_insert_with(|| PyDict::new(py).unbind())
                    .bind(py);
                current.update(data.bind(py).as_mapping())?;
                Ok(current.copy()?.into_any().unbind())
            })
        })
        .map(|future| future.unbind())
    }

    fn clear(&self, py: Python<'_>, key: Key) -> PyResult<Py<PyAny>> {
        let entries = self.entries.clone();
        pyo3_async_runtimes::tokio::future_into_py(py, async move {
            entries
                .lock()
                .map_err(|_| PyRuntimeError::new_err("storage lock poisoned"))?
                .remove(&key);
            Python::attach(|py| Ok(py.None()))
        })
        .map(|future| future.unbind())
    }
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<MemoryStorage>()
}
