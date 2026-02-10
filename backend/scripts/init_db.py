import sys
from werkzeug.security import generate_password_hash

from backend.extensions import db
from backend.models import User, Role, UserRoles
from backend.app import create_app   # assumes app factory pattern


def init_db():
    app = create_app()

    with app.app_context():
        print("[INIT] Creating database tables...")
        db.create_all()

        admin_role = Role.query.filter_by(name="admin").first()
        if not admin_role:
            admin_role = Role(
                name="admin",
                description="System administrator"
            )
            db.session.add(admin_role)
            print("[INIT] Admin role created")

        user_role = Role.query.filter_by(name="user").first()
        if not user_role:
            user_role = Role(
                name="user",
                description="Regular user"
            )
            db.session.add(user_role)
            print("[INIT] User role created")

        db.session.commit()

        admin_user = User.query.filter_by(name="admin").first() # admin user

        if not admin_user:
            admin_user = User(
                name="admin",
                password=generate_password_hash("admin123"),
                is_active=True
            )

            db.session.add(admin_user)
            db.session.commit()

            # assign admin role
            admin_user.roles.append(admin_role)
            db.session.commit()

            print("[INIT] Admin user created")
            print("        username : admin")
            print("        password : admin123")

        else:
            print("[INIT] Admin user already exists")

        print("[INIT] Database initialization complete")


if __name__ == "__main__":
    init_db()
