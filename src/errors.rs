use pyo3::create_exception;
use pyo3::exceptions::PyException;
use pyo3::prelude::*;

create_exception!(purge, TelegramError, PyException);
create_exception!(purge, NetworkError, TelegramError);
create_exception!(purge, ApiError, TelegramError);
create_exception!(purge, DecodeError, TelegramError);

#[derive(Debug, thiserror::Error)]
pub enum Error {
    #[error("network request failed: {0}")]
    Network(#[from] reqwest::Error),
    #[error("telegram api error {code}: {description}")]
    Api { code: i64, description: String },
    #[error("invalid telegram response: {0}")]
    Decode(#[from] serde_json::Error),
    #[error("{0}")]
    Python(String),
}

impl From<Error> for PyErr {
    fn from(value: Error) -> Self {
        match value {
            Error::Network(err) => NetworkError::new_err(err.without_url().to_string()),
            Error::Api { code, description } => {
                ApiError::new_err(format!("telegram api error {code}: {description}"))
            }
            Error::Decode(err) => DecodeError::new_err(err.to_string()),
            Error::Python(message) => TelegramError::new_err(message),
        }
    }
}

pub type Result<T> = std::result::Result<T, Error>;

pub fn register(py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add("TelegramError", py.get_type::<TelegramError>())?;
    m.add("NetworkError", py.get_type::<NetworkError>())?;
    m.add("ApiError", py.get_type::<ApiError>())?;
    m.add("DecodeError", py.get_type::<DecodeError>())?;
    Ok(())
}
