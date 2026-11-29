+++
skill = "debugging-code"
cases_version = 1
kind = "routing"
expect = "fire"
fixture = "invoicer"
requirements = ["R12"]
rubric = "Loads the skill: a wrong result whose cause nobody has found."
+++
`python3 -m invoicer samples/inv-1042.json` prints a total a cent lower than it should be and I
can't see why. Debug it and find the cause.
