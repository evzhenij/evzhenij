import hashlib

import httpx
from fastapi import APIRouter
from pydantic import BaseModel
from zxcvbn import zxcvbn

from app.database import SessionLocal, LeakedPassword

router = APIRouter()

class PasswordRequest(BaseModel):
    password: str

WARNINGS_RU = {
    "This is a top-10 common password.": "Это один из 10 самых популярных паролей.",
    "This is a top-100 common password.": "Это один из 100 самых популярных паролей.",
    "This is a very common password.": "Это очень распространенный пароль.",
    "This is similar to a commonly used password.": "Слишком похоже на часто используемый пароль.",
    "A word by itself is easy to guess.": "Одно слово угадать очень легко.",
    "Names and surnames by themselves are easy to guess.": "Имена и фамилии угадываются очень легко.",
    "Common names and surnames are easy to guess.": "Распространенные имена и фамилии легко угадать.",
    "Straight rows of keys are easy to guess.": "Комбинации вроде qwerty угадать легко.",
    "Short keyboard patterns are easy to guess.": "Короткие комбинации клавиш угадать легко.",
    "Repeats like \"aaa\" are easy to guess.": "Повторяющиеся символы (aaa) угадать легко.",
    "Repeats like \"abcabcabc\" are only slightly harder to guess than \"abc\".": "Повторы (abcabc) угадать немногим сложнее, чем просто abc.",
    "Sequences like abc or 6543 are easy to guess.": "Последовательности (123, abc) угадать легко.",
    "Recent years are easy to guess.": "Недавние годы (например, 2025) угадать легко.",
    "Dates are often easy to guess.": "Даты часто легко угадать.",
}

SUGGESTIONS_RU = {
    "Add another word or two. Uncommon words are better.": "Добавьте еще одно-два слова. Редкие слова лучше.",
    "Use a few words, avoid common phrases.": "Используйте несколько слов, избегайте общих фраз.",
    "No need for symbols, digits, or uppercase letters.": "Не обязательно использовать символы, цифры или заглавные буквы.",
    "Use a longer keyboard pattern with more turns.": "Используйте более длинную комбинацию клавиш.",
    "Avoid repeated words and characters.": "Избегайте повторяющихся слов и символов.",
    "Avoid sequences.": "Избегайте последовательностей (123, abc).",
    "Avoid recent years.": "Не используйте недавние годы.",
    "Avoid years that are associated with you.": "Не используйте годы, связанные с вами.",
    "Avoid dates and years that are associated with you.": "Не используйте даты и годы, связанные с вами.",
    "Capitalization doesn't help very much.": "Заглавные буквы помогают не сильно.",
    "All-uppercase is almost as easy to guess as all-lowercase.": "Пароль из заглавных букв угадать так же легко, как и из строчных.",
    "Reversed words aren't much harder to guess.": "Слова задом наперед угадать не сложнее.",
    "Predictable substitutions like '@' instead of 'a' don't help very much.": "Замены вроде '@' вместо 'a' мало помогают.",
}

def check_local_db(sha1_hash: str) -> bool:
    db = SessionLocal()
    exists = db.query(LeakedPassword).filter(LeakedPassword.sha1_hash == sha1_hash).first()
    db.close()
    return True if exists else False

def check_pwned(password: str):
    # Хэшируем пароль в SHA-1
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()

    if check_local_db(sha1_password):
        return "local"
    
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]

    # Отправляем только первые 5 символов хэша
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    
    try:
        response = httpx.get(url, timeout=5.0)
        if response.status_code == 200:
            # Локально ищем остаток хэша в ответе сервера
            hashes = (line.split(':') for line in response.text.splitlines())
            for h, count in hashes:
                if h == suffix:
                    return int(count)
    except httpx.RequestError as e:
        print(f"Ошибка при запросе к HIBP: {e}")
        
    return 0

@router.post("/check")
def check_password(req: PasswordRequest):
    pwd = req.password
    results = zxcvbn(pwd)
    
    raw_warning = results['feedback'].get('warning', '')
    warning_ru = WARNINGS_RU.get(raw_warning, raw_warning)
    
    raw_suggestions = results['feedback'].get('suggestions', [])
    final_suggestions = [SUGGESTIONS_RU.get(s, s) for s in raw_suggestions]

    if len(pwd) < 8:
        final_suggestions.append("Пароль должен содержать минимум 8 символов.")
        
    if not any(c.isupper() for c in pwd) or not any(c.islower() for c in pwd):
        final_suggestions.append("Используйте заглавные и строчные буквы.")
        
    if not any(c.isdigit() for c in pwd):
        final_suggestions.append("Добавьте хотя бы одну цифру.")

    final_suggestions = list(dict.fromkeys(final_suggestions))

    score = results['score']
    if len(pwd) < 8:
        score = min(score, 1) 

    # Проверяем, есть ли пароль в локальной бд и в базе утечек
    pwned_count = check_pwned(pwd)

    if pwned_count == "local":
        score = 0
        warning_ru = "Внимание! Этот пароль находится в локальной бд (MSSQL)."
        pwned_count = 999999
        final_suggestions.insert(0, "Никогда не используйте этот пароль, так как он уже скомпрометирован.")

    elif pwned_count > 0:
        score = 0
        warning_ru = "Внимание! Этот пароль находится в базе утечек HIBP."
        final_suggestions.insert(0, "Никогда не используйте этот пароль, так как он уже скомпрометирован.")

    if score == 0 and not final_suggestions:
        final_suggestions = ["Пароль слишком простой."]

    return {
        "score": score,
        "warning": warning_ru,
        "suggestions": final_suggestions,
        "pwned_count": pwned_count
    }