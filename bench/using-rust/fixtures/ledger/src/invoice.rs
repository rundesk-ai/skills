use crate::account::AccountId;
use crate::money::Cents;

/// A day, counted from the ledger's epoch. The ledger has no time of day.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub struct Day(pub u32);

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub struct InvoiceId(pub u32);

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Invoice {
    pub id: InvoiceId,
    pub account_id: AccountId,
    pub amount: Cents,
    pub due_on: Day,
    pub paid_on: Option<Day>,
}

impl Invoice {
    pub fn is_paid(&self) -> bool {
        self.paid_on.is_some()
    }
}

/// The total of the invoices' amounts.
pub fn total(invoices: &[Invoice]) -> Cents {
    invoices
        .iter()
        .map(|invoice| invoice.amount)
        .fold(Cents(0), |sum, amount| sum + amount)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn invoice(amount: i64, paid_on: Option<u32>) -> Invoice {
        Invoice {
            id: InvoiceId(1),
            account_id: AccountId(1),
            amount: Cents(amount),
            due_on: Day(10),
            paid_on: paid_on.map(Day),
        }
    }

    #[test]
    fn an_invoice_with_a_payment_day_is_paid() {
        assert!(invoice(500, Some(9)).is_paid());
        assert!(!invoice(500, None).is_paid());
    }

    #[test]
    fn total_adds_every_amount() {
        assert_eq!(
            total(&[invoice(500, None), invoice(250, Some(3))]),
            Cents(750)
        );
    }
}
