//! In-memory login sessions for sessiond.

use std::collections::HashMap;
use std::time::SystemTime;

pub struct Session {
    pub user: String,
    pub created: SystemTime,
    pub last_used: SystemTime,
}

#[derive(Default)]
pub struct Sessions {
    map: HashMap<String, Session>,
    next_id: u64,
}

impl Sessions {
    pub fn new() -> Self {
        Self::default()
    }

    /// Starts a session for `user` and returns its token.
    pub fn login(&mut self, user: &str) -> String {
        self.next_id += 1;
        let token = format!("t{}", self.next_id);
        let now = SystemTime::now();
        self.map.insert(
            token.clone(),
            Session { user: user.to_owned(), created: now, last_used: now },
        );
        println!("login {user} -> {token}");
        token
    }

    /// Returns the user a token belongs to, and marks the session as used.
    pub fn user_for(&mut self, token: &str) -> Option<String> {
        let session = self.map.get_mut(token)?;
        session.last_used = SystemTime::now();
        Some(session.user.clone())
    }

    pub fn logout(&mut self, token: &str) -> bool {
        self.map.remove(token).is_some()
    }

    pub fn len(&self) -> usize {
        self.map.len()
    }

    pub fn is_empty(&self) -> bool {
        self.map.is_empty()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn login_then_use_returns_the_user() {
        let mut sessions = Sessions::new();
        let token = sessions.login("alice");
        assert_eq!(sessions.user_for(&token).as_deref(), Some("alice"));
    }

    #[test]
    fn logout_removes_the_session() {
        let mut sessions = Sessions::new();
        let token = sessions.login("bob");
        assert!(sessions.logout(&token));
        assert_eq!(sessions.user_for(&token), None);
    }
}
