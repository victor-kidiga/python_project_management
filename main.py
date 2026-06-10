import argparse

parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="command")

add_user = subparsers.add_parser("add-user")

add_user.add_argument(
    "--name",
    required=True
)

args = parser.parse_args()

if args.command == "add-user":
    print(f"User {args.name} added")