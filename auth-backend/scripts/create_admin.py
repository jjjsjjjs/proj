"""관리자 계정 생성 스크립트

사용법:
    python -m scripts.create_admin admin@example.com adminuser strongpassword
"""
import sys

from app.core.security import hash_password
from app.database import SessionLocal
from app.models.user import User, UserRole


def main():
    
    if len(sys.argv) == 1:
        email = "admin@example.com"    # 원하는 이메일로 변경 가능
        username = "admin"            # 원하는 이름으로 변경 가능
        password = "adminpassword"    # 원하는 비밀번호로 변경 가능
    # ----------------------------------------------
    elif len(sys.argv) == 4:
        email, username, password = sys.argv[1:]
    else:
        print("Usage: python -m scripts.create_admin <email> <username> <password>")
        sys.exit(1)
        
    db = SessionLocal()
    try:
        if db.query(User).filter((User.email == email) | (User.username == username)).first():
            print("User already exists")
            sys.exit(1)
        user = User(
            email=email,
            username=username,
            hashed_password=hash_password(password),
            role=UserRole.admin,
        )
        db.add(user)
        db.commit()
        print(f"Admin created: id={user.id} email={user.email}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
