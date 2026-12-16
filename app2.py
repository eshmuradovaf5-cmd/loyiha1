class Kredit:
    def __init__(self, talaba, variant, fan, summa, yillik_foiz, muddat_oy):
        self.talaba = talaba
        self.variant = variant
        self.fan = fan
        self.summa = summa
        self.yillik_foiz = yillik_foiz
        self.muddat_oy = muddat_oy

    def oylik_stavka(self):
        return (self.yillik_foiz / 100) / 12

    def oylik_tolov(self):
        r = self.oylik_stavka()
        n = self.muddat_oy
        if r == 0:
            return self.summa / n
        return self.summa * (r * (1 + r)  ) / ((1 + r) )

    def jadval_hisoblash(self):
        jadval = []
        qoldiq = self.summa
        r = self.oylik_stavka()
        oylik = self.oylik_tolov()

        for oy in range(1, self.muddat_oy + 1):
            foiz_qismi = qoldiq * r
            asosiy_qism = oylik - foiz_qismi
            if oy == self.muddat_oy:
                asosiy_qism = qoldiq
                oylik = asosiy_qism + foiz_qismi
                qoldiq = 0.0
            else:
                qoldiq -= asosiy_qism
            jadval.append((oy, oylik, asosiy_qism, foiz_qismi, max(0.0, qoldiq)))
        return jadval

    def hisobot_matni(self):
        jadval = self.jadval_hisoblash()
        jami_tolov = sum(satr[1] for satr in jadval)
        jami_foiz = sum(satr[3] for satr in jadval)

        satrlar = [
            "=" * 75,
            f"Talaba: {self.talaba}",
            f"Variant: {self.variant} | Fan: {self.fan}",
            f"Kredit summasi: {self.summa:,.2f} | Yillik foiz: {self.yillik_foiz}% | Muddat: {self.muddat_oy} oy",
            "=" * 75,
            f"{'Oy':<4} | {'Oylik tolov':<14} | {'Asosiy qarz':<14} | {'Foiz':<12} | {'Qoldiq':<14}",
            "-" * 75,
        ]
        for oy, oylik, asosiy, foiz, qoldiq in jadval:
            satrlar.append(
                f"{oy:<4} | {oylik:<14,.2f} | {asosiy:<14,.2f} | {foiz:<12,.2f} | {qoldiq:<14,.2f}"
            )
        satrlar.extend([
            "-" * 75,
            f"Jami to'lov: {jami_tolov:,.2f}",
            f"Jami foiz to'lovi: {jami_foiz:,.2f}",
            "=" * 75,
        ])
        return "\n".join(satrlar)

    def faylga_saqlash(self, fayl_nomi="kredit_jadvali.txt"):
        matn = self.hisobot_matni()
        with open(fayl_nomi, "w", encoding="utf-8") as f:
            f.write(matn)
        return fayl_nomi


def asosiy():
    talaba = "Farangiz Eshmurodova Ilxom qizi"
    variant = 5
    fan = "Boshqaruv tizimlari"

    try:
        summa = float(input("Kredit summasini kiriting: "))
        yillik_foiz = float(input("Yillik foiz stavkasini (%) kiriting: "))
        muddat_oy = int(input("Kredit muddatini (oylarda) kiriting: "))

        if summa <= 0 or yillik_foiz < 0 or muddat_oy <= 0:
            raise ValueError("Kredit summasi va muddati musbat, foiz esa manfiy bo'lmasligi kerak.")

        kredit = Kredit(talaba, variant, fan, summa, yillik_foiz, muddat_oy)
        hisobot = kredit.hisobot_matni()
        print("\n" + hisobot)

        fayl = kredit.faylga_saqlash("kredit_jadvali_5_variant.txt")
        print(f"\nJadval '{fayl}' fayliga muvaffaqiyatli saqlandi.")

    except ValueError as e:
        print(f"Xatolik: Noto'g'ri qiymat kiritildi. ({e})")
    except OSError as e:
        print(f"Fayl yozishda xatolik yuz berdi: {e}")
    except Exception as e:
        print(f"Kutilmagan xatolik: {e}")


if __name__ == "__main__":
    asosiy()