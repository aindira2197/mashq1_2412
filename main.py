class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def complete_task(self,index):
        print(f"{self.tasks[index]} vazifa bajarildi")
        self.tasks.pop(index)

    def __str__(self):
        return f"Barcha vazifalar: {self.tasks}"


v = TodoList()
v.add_task("Homework")
v.add_task('wash dish')

print(v)
