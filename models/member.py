class Member:
    def __init__(self, member_id, name, member_type):
        self.member_id = member_id
        self.name = name
        self.member_type = member_type

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "member_type": self.member_type
        }

    def max_books_allowed(self):
        return 0


class StudentMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Student")

    def max_books_allowed(self):
        return 2


class FacultyMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Faculty")

    def max_books_allowed(self):
        return 5