from faker import Faker

from app import app
from models import db, User, Note

fake = Faker()

with app.app_context():
    print("Deleting old data...")
    Note.query.delete()
    User.query.delete()

    print("Creating users and notes...")
    for username in ["monicah", "george"]:
        user = User(username=username)
        user.set_password("password123")

        for i in range(15):
            note = Note(
                title=fake.sentence(nb_words=4),
                content=fake.paragraph(),
                category=fake.random_element(["General", "School", "Work"]),
            )
            user.notes.append(note)

        db.session.add(user)

    db.session.commit()
    print("Seeding done!")
