# Kutubxona hisobi tizimi

Kutubxonadagi kitoblarni ro'yxatga olish, qidirish, o'quvchilarga berish
va statistikani yuritish uchun konsol dasturi. "Python dasturlash tiliga kirish"
fanidan yakuniy loyiha.

## Imkoniyatlar
- Yangi kitob qo'shish va maydonlarni tekshirish (validatsiya)
- Kitoblarni nomi yoki muallifi bo'yicha qidirish
- Kitob berish va qaytarish holatini boshqarish (`javonda` / `berilgan`)
- Kutubxona statistikasi va `kutubxona.json` faylida saqlash

## O'rnatish va ishga tushirish
Talab: Python 3.12+. Tashqi kutubxonalar kerak emas.

```bash
git clone https://github.com/<login>/kutubxona.git
cd kutubxona
python main.py
```

## Loyiha tuzilmasi
| Fayl          | Vazifasi                         |
|---------------|----------------------------------|
| `kitob.py`    | `Kitob` klassi (model)           |
| `kutubxona.py`| `Kutubxona` klassi va JSON ombor |
| `main.py`     | Konsol menyusi                   |
| `demo.py`     | Avtomatik namoyish skripti       |

## Foydalanish
Menyudan raqam tanlang: `1` - qo'shish, `2` - ro'yxat, `3` - qidirish,
`4` - kitob berish, `5` - statistika, `0` - saqlash va chiqish.
Avtomatik demo: `python demo.py`

## Muallif
[Familiya Ism], [Guruh], UrDU, 2026
