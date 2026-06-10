import argparse
from services.storage import load_data, save_data
from rich.console import Console

console = Console()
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
# add-task
add_task = subparsers.add_parser(
    "add-task"
)

add_task.add_argument(
    "--project",
    required=True
)

add_task.add_argument(
    "--title",
    required=True
)

# complete-task
complete_task = subparsers.add_parser(
    "complete-task"
)

complete_task.add_argument(
    "--project",
    required=True
)

complete_task.add_argument(
    "--task",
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

    console.print(f"[green]User {args.name} added[/green]")

elif args.command == "list-users":

    data = load_data()

    for user in data["users"]:
        console.print(f"- {user['name']}")
elif args.command == "add-project":

    data = load_data()

    for user in data["users"]:

        if user["name"] == args.user:

            user["projects"].append({
                "title": args.title,
                "tasks": []
            })

            save_data(data)

            console.print(f"[green]Project '{args.title}' added[/green]")

            break
elif args.command == "list-projects":

    data = load_data()

    for user in data["users"]:

        if user["name"] == args.user:

            console.print(
                f"\n{user['name']}'s Projects:"
            )

            for project in user["projects"]:

                console.print(
                    f"[green]- {project['title']}[/green]"
                )

            break
elif args.command == "add-task":

    data = load_data()

    for user in data["users"]:

        for project in user["projects"]:

            if project["title"] == args.project:

                project["tasks"].append({
                    "title": args.title,
                    "completed": False
                })

                save_data(data)

                console.print("[green]Task added successfully[/green]")

                break
elif args.command == "complete-task":

    data = load_data()

    for user in data["users"]:

        for project in user["projects"]:

            if project["title"] == args.project:

                for task in project["tasks"]:

                    if task["title"] == args.task:

                        task["completed"] = True

                        save_data(data)

                        console.print("[green]Task marked as complete[/green]")

                        break