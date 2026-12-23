class Kitob:
    """Kutubxonadagi bitta kitobni ifodalovchi klass."""

    def __init__(self, nomi: str, muallif: str, yil: int, holat: str = "javonda"):
        # Ma'lumotlar to'g'riligini tekshirish (N1 talabi)
        if not nomi.strip():
            raise ValueError("Kitob nomi bo'sh bo'lishi mumkin emas")
        if not (1000 <= yil <= 2026):
            raise ValueError(f"Yil noto'g'ri oraliqda: {yil}")
        if holat not in ("javonda", "berilgan"):
            raise ValueError(f"Noto'g'ri holat: {holat}")

        self.nomi = nomi
        self.muallif = muallif
        self.yil = yil
        self.holat = holat

    def berish(self) -> bool:
        """Kitob javonda bo'lsa, holatini 'berilgan' ga o'zgartiradi."""
        if self.holat == "javonda":
            self.holat = "berilgan"
            return True
        return False

    def qaytarish(self) -> bool:
        """Berilgan kitobni javonga qaytaradi."""
        if self.holat == "berilgan":
            self.holat = "javonda"
            return True
        return False

    def lugatga(self) -> dict:
        """JSON faylga yozish uchun obyekt ma'lumotlarini lug'atga o'tkazadi."""
        return {
            "nomi": self.nomi,
            "muallif": self.muallif,
            "yil": self.yil,
            "holat": self.holat,
        }

    def __str__(self) -> str:
        return f"{self.nomi:<20} {self.muallif:<17} {self.yil:<6} {self.holat}"
