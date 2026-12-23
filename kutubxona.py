"""Kutubxona hisobi: kitob qo'shish, ro'yxat, qidirish, berish."""  # [2-commit] "qidirish" so'zi qo'shildi

kitoblar = []


def qosh(nomi, muallif, yil):
    """Ro'yxatga yangi kitob qo'shish."""
    kitoblar.append({"nomi": nomi, "muallif": muallif,
                     "yil": yil, "holat": "javonda"})


def royxat():
    """Barcha kitoblarni jadval ko'rinishida chiqarish."""
    print(f"{'No':<3}{'Nomi':<20}{'Muallif':<17}{'Yil':<6}Holat")
    for i, k in enumerate(kitoblar, start=1):
        print(f"{i:<3}{k['nomi']:<20}{k['muallif']:<17}"
              f"{k['yil']:<6}{k['holat']}")


# [2-commit] Yangi qidir() funksiyasi va undan oldingi bo'sh qatorlar qo'shildi
def qidir(soz):
    """Nomi yoki muallifida soz uchragan kitoblar."""
    soz = soz.lower()
    return [k for k in kitoblar
            if soz in k["nomi"].lower()
            or soz in k["muallif"].lower()]


def ber(nomi):
    """Kitob javonda bo'lsa, holatini 'berilgan' ga o'zgartirish."""
    for k in kitoblar:
        if k["nomi"] == nomi and k["holat"] == "javonda":
            k["holat"] = "berilgan"
            return True
    return False


if __name__ == "__main__":
    qosh("O'tkan kunlar", "Abdulla Qodiriy", 1926)
    qosh("Mehrobdan chayon", "Abdulla Qodiriy", 1929)
    qosh("Kecha va kunduz", "Cho'lpon", 1936)
    qosh("Ikki eshik orasi", "O'tkir Hoshimov", 1986)
    print("Berildi:", ber("Kecha va kunduz"))
    print("Yana berildi:", ber("Kecha va kunduz"))
    royxat()
    # [2-commit] Qidiruv funksiyasini sinovdan o'tkazish qatorlari qo'shildi
    topildi = [k["nomi"] for k in qidir("qodiriy")]
    print("Qidiruv 'qodiriy':", topildi)
