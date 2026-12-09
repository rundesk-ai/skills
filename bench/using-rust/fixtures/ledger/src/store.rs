use std::collections::BTreeMap;

use crate::account::{Account, AccountId};
use crate::invoice::Invoice;

#[derive(Debug, PartialEq, Eq)]
pub enum StoreError {
    UnknownAccount(AccountId),
}

/// Accounts and invoices held in memory.
#[derive(Debug, Default)]
pub struct Store {
    accounts: BTreeMap<AccountId, Account>,
    invoices: Vec<Invoice>,
}

impl Store {
    pub fn insert_account(&mut self, account: Account) {
        self.accounts.insert(account.id, account);
    }

    pub fn insert_invoice(&mut self, invoice: Invoice) {
        self.invoices.push(invoice);
    }

    pub fn fetch_account(&self, account_id: AccountId) -> Result<&Account, StoreError> {
        self.accounts
            .get(&account_id)
            .ok_or(StoreError::UnknownAccount(account_id))
    }

    pub fn fetch_accounts(&self) -> impl Iterator<Item = &Account> {
        self.accounts.values()
    }

    pub fn fetch_invoices(&self, account_id: AccountId) -> Result<Vec<Invoice>, StoreError> {
        self.fetch_account(account_id)?;
        Ok(self
            .invoices
            .iter()
            .filter(|invoice| invoice.account_id == account_id)
            .cloned()
            .collect())
    }
}
