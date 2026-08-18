from datetime import datetime, timezone

from app.core.database import get_db
from app.core.security import hash_password


class UserService:

    @staticmethod
    async def ensure_indexes() -> None:
        db    = get_db()
        await db["users"].create_index("email", unique=True)
        await db["users"].create_index("phone", unique=True)
        await db["users"].create_index("name", unique=False)



    @staticmethod
    async def get_by_email(email: str):
        db    = get_db()
        return await db["users"].find_one({"email": email.lower()})


    @staticmethod
    async def get_by_phone(phone: str):
        db    = get_db()
        return await db["users"].find_one({"phone": phone})


    @staticmethod
    async def get_by_id(user_id):
        db    = get_db()
        return await db["users"].find_one({"_id": user_id})
    

    @staticmethod
    async def create_user(name: str, email: str, phone: str, password: str, role: str = "patient") -> dict:
        db    = get_db()
        doc = {
            "name"            : name,
            "email"           : email,
            "phone"           : phone,
            "password_hash"   : hash_password(password),
            "role"            : role,
            "created_at"      : datetime.now(timezone.utc),
        }

        result = await db["users"].insert_one(doc)
        doc["_id"] = result.inserted_id
        return doc


    @staticmethod
    async def list_users(skip: int, limit: int, role: str | None = None) -> tuple[list[dict], int]:

        db    = get_db()
        query : dict = {}
        
        if role:
            query["role"] = role

        cursor    = db["users"].find(query).sort("created_at", -1).skip(skip).limit(limit)
        items     = await cursor.to_list(length=limit)
        total     = await db["users"].count_documents(query)
        
        return items, total