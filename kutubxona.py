import json
from pathlib import Path
from kitob import Kitob


class Kutubxona:
    """Kitoblar to'plamini boshqaruvchi va JSON bilan ishlovchi klass."""

    def __init__(self, fayl_yoli: str | Path = "kutubxona.json"):
        self.fayl_yoli = Path(fayl_yoli)
        self.kitoblar: list[Kitob] = []

    def qosh(self, kitob: Kitob) -> None:
        """Ro'yxatga yangi Kitob obyektini qo'shadi."""
        self.kitoblar.append(kitob)

    def ber(self, nomi: str) -> bool:
        """Nomi bo'yicha topilgan mavjud kitobni o'quvchiga beradi."""
        for k in self.kitoblar:
            if k.nomi.lower() == nomi.lower() and k.berish():
                return True
        return False

    def qidir(self, soz: str) -> list[Kitob]:
        """Nomi yoki muallifida qidirilayotgan so'z bor kitoblarni qaytaradi."""
        soz = soz.lower()
        return [
            k for k in self.kitoblar
            if soz in k.nomi.lower() or soz in k.muallif.lower()
        ]

    def statistika(self) -> dict:
        """Jami, javondagi va berilgan kitoblar sonini hisoblaydi."""
        jami = len(self.kitoblar)
        berilgan = sum(1 for k in self.kitoblar if k.holat == "berilgan")
        return {
            "jami": jami,
            "javonda": jami - berilgan,
            "berilgan": berilgan,
        }

    def saqlash(self) -> None:
        """Kitoblar ro'yxatini JSON faylga saqlaydi."""
        data = [k.lugatga() for k in self.kitoblar]
        self.fayl_yoli.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def yuklash(self) -> list[Kitob]:
        """JSON fayldan kitoblarni o'qib, Kitob obyektlarini tiklaydi."""
        if not self.fayl_yoli.exists():
            self.kitoblar = []
            return self.kitoblar
        data = json.loads(self.fayl_yoli.read_text(encoding="utf-8"))
        self.kitoblar = [Kitob(**item) for item in data]
        return self.kitoblar
