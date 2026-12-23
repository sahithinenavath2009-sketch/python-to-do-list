import json
from pathlib import Path

FILE_PATH = Path("tasks.json")


def load_tasks() -> list[dict]:
    if not FILE_PATH.exists():
        return []
    with FILE_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks: list[dict]) -> None:
    with FILE_PATH.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def view_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour To-Do List:")
    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{i}. [{status}] {task['title']}")


def add_task(tasks: list[dict], title: str) -> None:
    title = title.strip()
    if title:
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)
        print(f"Added: {title}")


def mark_done(tasks: list[dict], index: int) -> None:
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        save_tasks(tasks)
        print(f"Completed: {tasks[index - 1]['title']}")
    else:
        print("Invalid task number.")


def delete_task(tasks: list[dict], index: int) -> None:
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")
    else:
        print("Invalid task number.")


def main() -> None:
    tasks = load_tasks()
    while True:
        print("\n1. View tasks  2. Add task  3. Complete task  4. Delete task  5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            title = input("Enter task: ")
            add_task(tasks, title)
        elif choice == "3":
            view_tasks(tasks)
            try:
                num = int(input("Task number to mark done: "))
                mark_done(tasks, num)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            view_tasks(tasks)
            try:
                num = int(input("Task number to delete: "))
                delete_task(tasks, num)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
