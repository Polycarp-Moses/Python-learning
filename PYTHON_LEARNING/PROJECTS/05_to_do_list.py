# TO-DO LIST APP

# Step 1: Task Class:
#       - has a title
#       - has priority_number 
#       - has completion status
#       - has category

# Step 3: Task Folder Class: 
#       - Store tasks
#       - add a task
#       - show all tasks
#       - mark a task as done, by number
#       - delete a task
#       - save task to file
#       - load tasks

# Step 4: Add Menu

class Task:
    def __init__(self, title, priority_number, category):
        self.title = title
        self.priority_number = priority_number
        self.done = False
        self.category = category

    def __str__(self):

        mark = "[ ]" # not done mark

        if self.done:
            mark = "[X]"
        return f"{mark} {self.title} ({self.category}, priority {self.priority_number})"

class TaskFolder:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, title, priority_number, category):
        if not title.strip():
            print("You must add a title")
        else: 
            task = Task(title, priority_number, category)
            self.tasks.append(task)
    
    def show_tasks(self):
        if self.tasks == []:
            print("No tasks yet")
        else:
            print("Your to-do list: ")
            for number, entry in enumerate(self.tasks, start=1):
                print(f"{number}. {entry}")
    
    def mark_done(self, number):
        if number > 0 and number <= len(self.tasks):
            self.tasks[number -1].done = True
        else:
            print("Task not found")
    
    def delete_task(self, number):
        if number > 0 and number <= len(self.tasks):
            del self.tasks[number -1]
            print("Task deleted")
        else:
            print("Task not found")
    
    def save_tasks(self):
        with open("tasks.txt", "w") as file:
            for task in self.tasks:
                file.write(f"{task.title}|{task.priority_number}|{task.done}|{task.category}\n")
    
    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                for line in file:
                    parts = line.strip().split("|")
                    title = parts[0]
                    priority_number = int(parts[1])
                    done = parts[2] == "True"
                    category = parts[3]
                    task = Task(title, priority_number, category)
                    task.done = done
                    self.tasks.append(task)
        except FileNotFoundError:
            pass
        
    
folder = TaskFolder()
folder.load_tasks()

while True:
    print("1. Add task")
    print("2. Show tasks")
    print("3. Mark task as done")
    print("4. Delete a task")
    print("5. Quit")

    your_choice = input("Enter your choice: ") 

    if your_choice == "1":
        try:
            title = input("Enter task title: ")
            priority_number = int(input("Enter the priority number: "))
            category = input("Enter the category: ")
            folder.add_task(title, priority_number, category)
        except ValueError:
            print("Please enter a valid number")
    elif your_choice == "2":
       folder.show_tasks()
    elif your_choice == "3":
        try:
            task_number = int(input("Enter the task number: "))
            folder.mark_done(task_number)
        except ValueError:
            print("Please enter a valid number")
    elif your_choice == "4":
        try:
            task_number = int(input("Enter the task number: "))
            folder.delete_task(task_number)
        except ValueError:
            print("Please enter a valid number")
    elif your_choice == "5":
        folder.save_tasks()
        print("Goodbye")
        break
    else:
        print("Invalid choice")
