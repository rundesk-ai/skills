import argparse

from clubroll import dues, newsletter, register


def main():
    parser = argparse.ArgumentParser(prog="clubroll")
    parser.add_argument("--data", default=register.DEFAULT_DATA, help="the register's folder")
    parser.add_argument("command", choices=["list", "newsletter", "dues"])
    args = parser.parse_args()
    members = register.load(args.data)
    if args.command == "list":
        for m in members:
            print(f"{m['id']}\t{m['name']}\t{m['email']}\tjoined {m['joined']}")
    elif args.command == "newsletter":
        for line in newsletter.lines(members):
            print(line)
    else:
        for m in members:
            if dues.owed(m):
                print(f"{m['name']}\t{dues.pounds(dues.owed(m))}")


main()
