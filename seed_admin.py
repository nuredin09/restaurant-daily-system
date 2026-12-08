from getpass import getpass
from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    db.create_all()
    if User.query.filter_by(role="admin").first():
        print("An admin account already exists. No new admin was created.")
    else:
        full_name = input("Admin full name: ").strip()
        username = input("Admin username: ").strip()
        password = getpass("Admin password (at least 8 characters): ")
        if len(password) < 8:
            raise SystemExit("Password must be at least 8 characters.")
        if not full_name or not username:
            raise SystemExit("Name and username are required.")
        user = User(full_name=full_name, username=username, role="admin")
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        print("Admin account created.")
