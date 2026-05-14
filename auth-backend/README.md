# Auth Backend (FastAPI + SQLAlchemy + Alembic + SQLite)

DB 설계 + 인증만 포함한 최소 구성. 처음 요청하신 1번 역할 범위입니다.

## 담당 범위
- DB 전체 스키마 설계, Alembic 마이그레이션 관리
- `users` 테이블, JWT 회원가입/로그인 API
- 권한 미들웨어 (일반 유저 vs 관리자)
- `database.py`, `models/`, `migrations/`

## 구조
```
auth-backend/
├── app/
│   ├── database.py          # SQLite + check_same_thread=False
│   ├── core/
│   │   ├── config.py        # 환경변수
│   │   ├── security.py      # bcrypt + JWT
│   │   └── deps.py          # get_current_user / require_admin 미들웨어
│   ├── models/user.py       # User + UserRole(enum: user/admin)
│   ├── schemas/user.py
│   ├── routers/
│   │   ├── auth.py          # /auth/register, /auth/login, /auth/me
│   │   └── users.py         # /users (admin), /users/{id}/role (admin)
│   └── main.py
├── migrations/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/0001_initial.py
├── scripts/create_admin.py
├── alembic.ini
├── requirements.txt
└── .env.example
```

## 실행
```bash
cp .env.example .env
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

## 관리자 생성
```bash
python -m scripts.create_admin admin@example.com admin strongpass
```

## 주요 엔드포인트
| 메서드 | 경로 | 권한 | 설명 |
|---|---|---|---|
| POST | `/auth/register` | public | 회원가입 |
| POST | `/auth/login` | public | OAuth2 form (username=email 또는 username) |
| GET  | `/auth/me` | user | 내 정보 |
| GET  | `/users/` | admin | 전체 유저 목록 |
| PATCH| `/users/{id}/role` | admin | 권한 변경 |

## 노트
- SQLite 사용 시 `connect_args={"check_same_thread": False}` 가 `app/database.py`에서 자동 적용됩니다.
- 다른 DB(PostgreSQL/MySQL 등)로 바꾸려면 `.env`의 `DATABASE_URL`만 변경하면 됩니다.
- JWT는 HS256, 만료시간은 `ACCESS_TOKEN_EXPIRE_MINUTES`로 조절합니다.
