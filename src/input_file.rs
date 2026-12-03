use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;
use pyo3::types::PyBytes;

#[pyclass(module = "purge", frozen)]
pub struct InputFile {
    #[pyo3(get)]
    data: Py<PyBytes>,
    #[pyo3(get)]
    filename: String,
}

#[pymethods]
impl InputFile {
    #[new]
    fn new(data: Py<PyBytes>, filename: String) -> PyResult<Self> {
        if filename.is_empty() {
            return Err(PyValueError::new_err("filename must not be empty"));
        }
        Ok(Self { data, filename })
    }
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<InputFile>()
}
