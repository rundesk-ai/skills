//! Prints a sample ledger report. `ledger totals` lists each open account's invoiced total.

use std::io::{self, Write};
use std::process::ExitCode;

use ledger::account::{Account, AccountId};
use ledger::invoice::{Day, Invoice, InvoiceId};
use ledger::money::Cents;
use ledger::report::write_account_totals;
use ledger::store::Store;

fn sample_store() -> Store {
    let mut store = Store::default();
    store.insert_account(Account {
        id: AccountId(1),
        name: "Harbor Bakery".into(),
        is_closed: false,
    });
    store.insert_account(Account {
        id: AccountId(2),
        name: "Pine Street Books".into(),
        is_closed: false,
    });
    store.insert_invoice(Invoice {
        id: InvoiceId(1),
        account_id: AccountId(1),
        amount: Cents(12_500),
        due_on: Day(5),
        paid_on: Some(Day(4)),
    });
    store.insert_invoice(Invoice {
        id: InvoiceId(2),
        account_id: AccountId(1),
        amount: Cents(8_000),
        due_on: Day(20),
        paid_on: None,
    });
    store.insert_invoice(Invoice {
        id: InvoiceId(3),
        account_id: AccountId(2),
        amount: Cents(4_250),
        due_on: Day(12),
        paid_on: None,
    });
    store
}

fn main() -> ExitCode {
    let command = std::env::args().nth(1).unwrap_or_default();
    let store = sample_store();
    let mut out = io::stdout().lock();
    let result = match command.as_str() {
        "totals" => write_account_totals(&store, &mut out),
        _ => {
            eprintln!("usage: ledger totals");
            return ExitCode::FAILURE;
        }
    };
    match result.map(|()| out.flush()) {
        Ok(Ok(())) => ExitCode::SUCCESS,
        Ok(Err(error)) => {
            eprintln!("ledger: {error}");
            ExitCode::FAILURE
        }
        Err(error) => {
            eprintln!("ledger: {error:?}");
            ExitCode::FAILURE
        }
    }
}
