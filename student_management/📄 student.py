class Student:
    def __init__(self, name, roll, email, department):
        self.name = name
        self.roll = roll
        self.email = email
        self.department = department

    def to_list(self):
        return [self.name, str(self.roll), self.email, self.department]

