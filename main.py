import argparse
from services.storage import load_data, save_data
parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="command")

add_user = subparsers.add_parser("add-user")

add_user.add_argument(
    "--name",
    required=True
)
list_users = subparsers.add_parser(
    "list-users"
)
# add-project

add_project = subparsers.add_parser(
    "add-project"
)

add_project.add_argument(
    "--user",
    required=True
)

add_project.add_argument(
    "--title",
    required=True
)

# list-projects

list_projects = subparsers.add_parser(
    "list-projects"
)

list_projects.add_argument(
    "--user",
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

elif args.command == "list-users":

    data = load_data()

    for user in data["users"]:
        print(user["name"])
elif args.command == "add-project":

    data = load_data()

    for user in data["users"]:

        if user["name"] == args.user:

            user["projects"].append({
                "title": args.title,
                "tasks": []
            })

            save_data(data)

            print(
                f"Project '{args.title}' added"
            )

            break
elif args.command == "list-projects":

    data = load_data()

    for user in data["users"]:

        if user["name"] == args.user:

            print(
                f"\n{user['name']}'s Projects:"
            )

            for project in user["projects"]:

                print(
                    f"- {project['title']}"
                )

            break