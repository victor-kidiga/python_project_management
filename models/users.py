class User:
    id_counter = 1

    def __init__(self, name, email):
        self._id = User.id_counter
        User.id_counter += 1

        self._name = name
        self._email = email
        self.projects = []

    # ---------------- ID ----------------
    @property
    def id(self):
        return self._id

    # ---------------- NAME ----------------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

    # ---------------- EMAIL ----------------
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email")
        self._email = value

    # ---------------- METHODS ----------------
    def add_project(self, project):
        self.projects.append(project)

    def __repr__(self):
        return f"User(id={self.id}, name={self.name}, email={self.email})"