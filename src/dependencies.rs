use pyo3::exceptions::PyTypeError;
use pyo3::prelude::*;

#[pyclass(module = "purge", frozen)]
pub struct Dependency {
    #[pyo3(get)]
    factory: Py<PyAny>,
}

#[pymethods]
impl Dependency {
    #[new]
    fn new(factory: Bound<'_, PyAny>) -> PyResult<Self> {
        if !factory.is_callable() {
            return Err(PyTypeError::new_err("dependency factory must be callable"));
        }
        Ok(Self {
            factory: factory.unbind(),
        })
    }
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Dependency>()
}
