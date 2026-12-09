//! Reads commands from stdin: `login <user>`, `use <token>`, `logout <token>`.

use std::io::{self, BufRead};

use sessiond::Sessions;

fn main() -> io::Result<()> {
    let mut sessions = Sessions::new();
    for line in io::stdin().lock().lines() {
        let line = line?;
        match line.split_once(' ') {
            Some(("login", user)) => {
                sessions.login(user);
            }
            Some(("use", token)) => match sessions.user_for(token) {
                Some(user) => println!("ok {user}"),
                None => println!("denied"),
            },
            Some(("logout", token)) => println!("{}", sessions.logout(token)),
            _ => eprintln!("unknown command: {line}"),
        }
    }
    Ok(())
}
