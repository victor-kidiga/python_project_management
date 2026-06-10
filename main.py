import argparse
from services.storage import load_data, save_data
parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="command")

add_user = subparsers.add_parser("add-user")

add_user.add_argument(
    "--name",
    required=True
)

args = parser.parse_args()

if args.command == "add-user":

    data = load_data()

    data["users"].append({
        "name": args.name,
        "projects": []
    })

    save_data(data)

    print(f"User {args.name} added")