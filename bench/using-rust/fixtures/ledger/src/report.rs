use std::io::{self, Write};

use crate::invoice::total;
use crate::store::{Store, StoreError};

/// Writes one line per open account: its name and the total it has been invoiced.
pub fn write_account_totals(store: &Store, out: &mut impl Write) -> Result<(), ReportError> {
    for account in store.fetch_accounts().filter(|account| !account.is_closed) {
        let invoices = store.fetch_invoices(account.id)?;
        writeln!(out, "{}\t{}", account.name, total(&invoices))?;
    }
    Ok(())
}

#[derive(Debug)]
pub enum ReportError {
    Store(StoreError),
    Write(io::Error),
}

impl From<StoreError> for ReportError {
    fn from(error: StoreError) -> Self {
        ReportError::Store(error)
    }
}

impl From<io::Error> for ReportError {
    fn from(error: io::Error) -> Self {
        ReportError::Write(error)
    }
}
