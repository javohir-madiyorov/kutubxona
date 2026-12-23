from pathlib import Path
from kitob import Kitob
from kutubxona import Kutubxona

# Asosiy kutubxona.json fayliga tegmaslik uchun vaqtinchalik fayl
DEMO_FAYL = Path(__file__).with_name("demo_kutubxona.json")


def qadam(n: int, matn: str) -> None:
    """Namoyish qadamlarini sarlavha bilan ajratib chiqaradi."""
    print(f"\n--- {n}-qadam: {matn} ---")


print("=== Kutubxona hisobi tizimi: namoyish ===")

qadam(1, "Kitob va Kutubxona obyektlarini yaratish (F1, F2)")
kutubxona = Kutubxona(DEMO_FAYL)
for k in [
    Kitob("O'tkan kunlar", "Abdulla Qodiriy", 1926),
    Kitob("Mehrobdan chayon", "Abdulla Qodiriy", 1929),
    Kitob("Kecha va kunduz", "Cho'lpon", 1936),
    Kitob("Ikki eshik orasi", "O'tkir Hoshimov", 1986),
]:
    kutubxona.qosh(k)
    print(k)

qadam(2, "Noto'g'ri ma'lumotdan himoya (N1)")
try:
    Kitob("Noma'lum", "Muallif", 3000)
except ValueError as xato:
    print("Ushlandi:", xato)

qadam(3, "Kitob berish va qayta urinish (F3)")
print("Berildi (Kecha va kunduz):", kutubxona.ber("Kecha va kunduz"))
print("Yana berildi:", kutubxona.ber("Kecha va kunduz"))

qadam(4, "Kitob qidirish va statistika (F4)")
topildi = [k.nomi for k in kutubxona.qidir("qodiriy")]
print("Qidiruv 'qodiriy':", topildi)
print("Statistika:", kutubxona.statistika())

qadam(5, "Saqlash va qayta yuklash (F5)")
kutubxona.saqlash()
yangi_ombor = Kutubxona(DEMO_FAYL)
qayta = yangi_ombor.yuklash()
print("Fayldan o'qildi:", len(qayta), "ta kitob")
DEMO_FAYL.unlink()  # vaqtinchalik faylni o'chirish

print("\nDemo muvaffaqiyatli yakunlandi.")
