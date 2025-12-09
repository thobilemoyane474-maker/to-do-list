class ToDoList:
    def __init__(self):
        self.tasks = []

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")

    def add_task(self):
        task = input("Enter a new task: ")
        self.tasks.append(task)
        print("Task added successfully.")

    def remove_task(self):
        if not self.tasks:
            print("No tasks available to remove.")
        else:
            self.view_tasks()
            try:
                task_number = int(input("Enter the task number to remove: "))
                if 1 <= task_number <= len(self.tasks):
                    del self.tasks[task_number - 1]
                    print("Task removed successfully.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def run(self):
        while True:
            print("\nTo-Do List Menu:")
            print("1. View Tasks")
            print("2. Add Task")
            print("3. Remove Task")
            print("4. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                self.view_tasks()
            elif choice == "2":
                self.add_task()
            elif choice == "3":
                self.remove_task()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    todo_list = ToDoList()
    todo_list.run()
