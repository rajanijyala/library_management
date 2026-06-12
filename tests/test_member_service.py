from services import library_service
from models.member import StudentMember


class FakeCollection:
    def __init__(self):
        self.docs = []

    def find_one(self, query):
        return next((doc for doc in self.docs if doc["member_id"] == query["member_id"]), None)

    def insert_one(self, doc):
        self.docs.append(doc)


def test_add_member_inserts_new_member():
    fake_collection = FakeCollection()
    library_service.members_collection = fake_collection

    member = StudentMember(1, "Asha")
    library_service.add_member(member)

    assert fake_collection.docs[0]["member_id"] == 1
    assert fake_collection.docs[0]["name"] == "Asha"
    assert fake_collection.docs[0]["member_type"] == "Student"
