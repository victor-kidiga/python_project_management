class Task:
    id_counter = 1

    def __init__(self, title, assigned_to=None):
        self._id = Task.id_counter
        Task.id_counter += 1

        self._title = title
        self._status = "pending"
        self._assigned_to = assigned_to

    # ---------------- TITLE ----------------
    @property
    def title(self):
        return self._title

    # ---------------- STATUS ----------------
    @property
    def status(self):
        return self._status

    def complete(self):
        self._status = "done"

    # ---------------- ASSIGNED ----------------
    @property
    def assigned_to(self):
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, value):
        self._assigned_to = value

    def __repr__(self):
        return f"Task({self.title}, status={self.status})"