class Project:
    id_counter = 1

    def __init__(self, title, description, due_date):
        self._id = Project.id_counter
        Project.id_counter += 1

        self._title = title
        self._description = description
        self._due_date = due_date
        self.tasks = []

    # ---------------- TITLE ----------------
    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Title required")
        self._title = value

    # ---------------- METHODS ----------------
    def add_task(self, task):
        self.tasks.append(task)

    def __repr__(self):
        return f"Project({self.title}, due={self._due_date})"