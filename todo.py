import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "todos.json"


def load():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save(todos):
    DATA_FILE.write_text(json.dumps(todos, indent=2))


def add(text):
    todos = load()
    todos.append({"text": text, "done": False})
    save(todos)
    print(f"Added: {text}")


def list_todos():
    todos = load()
    if not todos:
        print("No todos yet.")
        return
    for i, todo in enumerate(todos):
        status = "x" if todo["done"] else " "
        print(f"[{status}] {i + 1}. {todo['text']}")


def complete(index):
    todos = load()
    todos[index - 1]["done"] = True
    save(todos)
    print(f"Completed: {todos[index - 1]['text']}")


def delete(index):
    todos = load()
    removed = todos.pop(index - 1)
    save(todos)
    print(f"Deleted: {removed['text']}")


USAGE = """Usage:
  python todo.py add <task>
  python todo.py list
  python todo.py done <number>
  python todo.py delete <number>"""


def main():
    args = sys.argv[1:]
    if not args:
        print(USAGE)
        return

    cmd = args[0]

    if cmd == "add" and len(args) >= 2:
        add(" ".join(args[1:]))
    elif cmd == "list":
        list_todos()
    elif cmd == "done" and len(args) == 2:
        complete(int(args[1]))
    elif cmd == "delete" and len(args) == 2:
        delete(int(args[1]))
    else:
        print(USAGE)


if __name__ == "__main__":
    main()
