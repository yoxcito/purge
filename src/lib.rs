#![allow(unused)]

mod client;
mod dependencies;
mod enums;
mod errors;
mod input_file;
mod methods;
mod storage;
mod types;
mod util;

use pyo3::prelude::*;

#[pymodule]
pub mod _native {
    use super::*;

    #[pymodule_init]
    fn init(m: &Bound<'_, PyModule>) -> PyResult<()> {
        let py = m.py();
        client::register(py, m)?;
        dependencies::register(m)?;
        storage::register(m)?;
        input_file::register(m)?;
        enums::register(py, m)?;
        errors::register(py, m)?;
        util::requests::register(py, m)?;
        util::responses::register(py, m)?;
        util::serialization::register(py, m)?;
        types::register(py, m)?;
        util::objects::register(py, m)?;
        util::filters::register(py, m)?;
        methods::register(py, m)?;
        Ok(())
    }
}
