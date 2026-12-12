import hashlib

from app.database import LeakedPassword, SessionLocal, init_db

COMMON_PASSWORDS = [
    "123456", "password", "12345678", "qwerty", "123456789", 
    "12345", "1234", "111111", "1234567", "dragon", 
    "123123", "baseball", "abc123", "football", "monkey",
    "letmein", "shadow", "master", "666666", "qwertyuiop",
    "123321", "mustang", "1234567890", "michael", "654321",
    "superman", "1qaz2wsx", "7777777", "121212", "000000",
    "qazwsx", "123qwe", "killer", "trustno1", "jordan",
    "jennifer", "zxcvbnm", "asdfgh", "hunter", "buster",
    "soccer", "harley", "batman", "andrew", "tigger",
    "sunshine", "iloveyou", "2000", "charlie", "robert"
]

def seed_db():
    init_db()
    db = SessionLocal()
    print("Инициализация локальной базы утечек...")
    for pwd in COMMON_PASSWORDS:
        sha1 = hashlib.sha1(pwd.encode()).hexdigest().upper()
        exists = db.query(LeakedPassword).filter(LeakedPassword.sha1_hash == sha1).first()
        if not exists:
            db.add(LeakedPassword(sha1_hash=sha1))
    db.commit()
    db.close()
    print("Локальная база утечек успешно заполнена!")