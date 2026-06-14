# Simple To-Do List Application
# Features: Add, remove, mark complete, view tasks
# File persistence: Tasks saved to .txt file

def load_tasks(filename="tasks.txt"):
    """Load tasks from file."""
    tasks = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    # Format: task_name|completed
                    task_name, completed = line.split("|")
                    tasks.append({
                        "task": task_name,
                        "completed": completed == "True"
                    })
    except FileNotFoundError:
        # File doesn't exist yet - start with empty list
        pass
    return tasks

def save_tasks(tasks, filename="tasks.txt"):
    """Save tasks to file."""
    with open(filename, "w") as file:
        for task in tasks:
            # Format: task_name|completed
            file.write(f"{task['task']}|{task['completed']}\n")

def display_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\n" + "=" * 50)
        print("📝 Your to-do list is empty.")
        print("=" * 50)
    else:
        print("\n" + "=" * 50)
        print("📝 TO-DO LIST")
        print("=" * 50)
        for i, task in enumerate(tasks, start=1):
            status = "✅ Done" if task["completed"] else "⏳ Not Done"
            print(f"{i}. {task['task']} ({status})")
        print("=" * 50)

def add_task(tasks):
    """Add a new task."""
    print("\n" + "=" * 50)
    task_name = input("Enter the task: ").strip()
    
    if task_name:
        tasks.append({
            "task": task_name,
            "completed": False
        })
        print(f"\n✅ Task '{task_name}' added to your to-do list!")
    else:
        print("\n❌ Task name cannot be empty!")
    print("=" * 50)

def mark_completed(tasks):
    """Mark a task as completed."""
    display_tasks(tasks)
    
    if not tasks:
        return
    
    print("\n" + "=" * 50)
    try:
        task_number = int(input("Enter the task number to mark as completed: "))
        
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            print(f"\n✅ Task {task_number} marked as completed!")
        else:
            print("\n❌ Invalid task number! Please enter a valid number.")
    except ValueError:
        print("\n❌ Please enter a valid number!")
    print("=" * 50)

def remove_task(tasks):
    """Remove a task from the list."""
    display_tasks(tasks)
    
    if not tasks:
        return
    
    print("\n" + "=" * 50)
    try:
        task_number = int(input("Enter the task number to remove: "))
        
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print(f"\n✅ Task '{removed_task['task']}' removed from your to-do list!")
        else:
            print("\n❌ Invalid task number! Please enter a valid number.")
    except ValueError:
        print("\n❌ Please enter a valid number!")
    print("=" * 50)

def main():
    """Main program loop."""
    # Load tasks from file
    tasks = load_tasks()
    
    print("\n" + "=" * 50)
    print("📝 SIMPLE TO-DO LIST APPLICATION")
    print("=" * 50)
    print(f"📌 Total tasks: {len(tasks)}")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Display to-do list")
        print("2. Add a task")
        print("3. Mark a task as completed")
        print("4. Remove a task")
        print("5. Quit")
        print("=" * 50)
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
            save_tasks(tasks)  # Save after adding
        elif choice == "3":
            mark_completed(tasks)
            save_tasks(tasks)  # Save after marking
        elif choice == "4":
            remove_task(tasks)
            save_tasks(tasks)  # Save after removing
        elif choice == "5":
            print("\n" + "=" * 50)
            print("👋 Thanks for using To-Do List! Goodbye!")
            print("=" * 50)
            break
        else:
            print("\n❌ Invalid choice! Please enter a valid option (1-5).")
        print("=" * 50)

if __name__ == "__main__":
    main()
