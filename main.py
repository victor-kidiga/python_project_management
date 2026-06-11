import argparse
from rich import print
from services.storage import load_data, save_data
from services.utils import find_user, find_project


def main():
    parser = argparse.ArgumentParser(
        description="Project Management CLI - manage users, projects, and tasks from the terminal.",
        epilog=(
            "Examples:\n"
            "  python main.py add-user --name Alice --email alice@example.com\n"
            "  python main.py add-project --user Alice --title 'App' --description 'Build app' --due_date 2026-12-31\n"
            "  python main.py add-task --project 'App' --title 'Design UI'\n"
            "  python main.py complete-task --project 'App' --task 'Design UI'\n"
            "  python main.py list-projects --user Alice\n"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command")

    # ---------------- USERS ----------------
    add_user = sub.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    list_projects = sub.add_parser("list-projects")
    list_projects.add_argument("--user", required=True)

    # ---------------- PROJECTS ----------------
    add_project = sub.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", required=True)
    add_project.add_argument("--due_date", required=True)

    # ---------------- TASKS ----------------
    add_task = sub.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    complete_task = sub.add_parser("complete-task")
    complete_task.add_argument("--project", required=True)
    complete_task.add_argument("--task", required=True)

    # ===================== COMMAND DEFINITIONS =====================
    delete_user = sub.add_parser("delete-user")
    delete_user.add_argument("--name", required=True)

    delete_project = sub.add_parser("delete-project")
    delete_project.add_argument("--user", required=True)
    delete_project.add_argument("--title", required=True)

    delete_task = sub.add_parser("delete-task")
    delete_task.add_argument("--project", required=True)
    delete_task.add_argument("--task", required=True)

    update_user = sub.add_parser("update-user")
    update_user.add_argument("--name", required=True)
    update_user.add_argument("--email", required=True)

    update_project = sub.add_parser("update-project")
    update_project.add_argument("--project", required=True)
    update_project.add_argument("--description", required=True)
    update_project.add_argument("--due_date", required=True)

    update_task = sub.add_parser("update-task")
    update_task.add_argument("--project", required=True)
    update_task.add_argument("--task", required=True)
    update_task.add_argument("--status", required=True)

    args = parser.parse_args()

    if not args.command:
        print("[bold cyan]Project Management CLI[/bold cyan]")
        print("This project manages users, projects, and project tasks from the terminal.")
        print("Use the commands below to create users, add projects, add tasks, complete tasks, update data, and delete entries.")
        parser.print_help()
        return

    data = load_data()

    # ---------------- LOGIC ----------------
    if args.command == "add-user":
        data["users"].append({
            "name": args.name,
            "email": args.email,
            "projects": []
        })

        save_data(data)
        print(f"[green]User {args.name} created[/green]")

    elif args.command == "add-project":
        user = find_user(data, args.user)

        if not user:
            print("[red]User not found[/red]")
            return

        user["projects"].append({
            "title": args.title,
            "description": args.description,
            "due_date": args.due_date,
            "tasks": []
        })

        save_data(data)
        print(f"[green]Project '{args.title}' added[/green]")

    elif args.command == "list-projects":
        user = find_user(data, args.user)

        if user:
            print(f"\n[bold]{user['name']} Projects:[/bold]")
            for p in user["projects"]:
                print(f"- {p.get('title', 'Unknown')} ({p.get('due_date', 'No date')})")

    elif args.command == "add-task":
        for u in data["users"]:
            for p in u["projects"]:
                if p["title"] == args.project:
                    p["tasks"].append({
                        "title": args.title,
                        "status": "pending"
                    })

        save_data(data)
        print("[green]Task added[/green]")

    elif args.command == "complete-task":
        for u in data["users"]:
            for p in u["projects"]:
                for t in p["tasks"]:
                    if t["title"] == args.task:
                        t["status"] = "done"

        save_data(data)
        print("[green]Task completed[/green]")

    elif args.command == "delete-user":
        data["users"] = [u for u in data["users"] if u["name"] != args.name]
        save_data(data)
        print("User deleted")

    elif args.command == "delete-task":
        for user in data["users"]:
            for project in user["projects"]:
                if project["title"] == args.project:
                    project["tasks"] = [
                        t for t in project["tasks"]
                        if t["title"] != args.task
                    ]

        save_data(data)
        print("Task deleted")

    elif args.command == "update-user":
        for user in data["users"]:
            if user["name"] == args.name:
                user["email"] = args.email

        save_data(data)
        print("User updated")

    elif args.command == "update-project":
        for user in data["users"]:
            for project in user["projects"]:
                if project["title"] == args.project:
                    project["description"] = args.description
                    project["due_date"] = args.due_date

        save_data(data)
        print("Project updated")

    elif args.command == "update-task":
        for user in data["users"]:
            for project in user["projects"]:
                for task in project["tasks"]:
                    if task["title"] == args.task:
                        task["status"] = args.status

        save_data(data)
        print("Task updated")


if __name__ == "__main__":
    main()
