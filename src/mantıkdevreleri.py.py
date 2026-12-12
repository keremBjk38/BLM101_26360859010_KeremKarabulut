# ============================================================
# 1. TEMEL MANTIK KAPILARI
# ============================================================

def AND(a, b):
    # İki giriş de 1 ise 1, diğer tüm durumlarda 0 döndürür
    if a == 1 and b == 1:
        return 1
    else:
        return 0


def OR(a, b):
    # Girişlerden en az biri 1 ise 1, ikisi de 0 ise 0 döndürür
    if a == 1 or b == 1:
        return 1
    else:
        return 0


def XOR(a, b):
    # Girişler birbirinden farklıysa 1, aynıysa 0 döndürür
    if a != b:
        return 1
    else:
        return 0


# ============================================================
# 2. YARI TOPLAYICI (HALF ADDER)
# ============================================================

def half_adder(a, b):
    # Sadece iki biti toplar, geriye (toplam, elde) döndürür
    toplam = XOR(a, b)
    elde = AND(a, b)
    return toplam, elde


# ============================================================
# 3. TAM TOPLAYICI (FULL ADDER)
# ============================================================

def full_adder(a, b, gelen_elde):
    # a, b ve sağdaki basamaktan gelen eldeyi toplar
    # 1. adım: Önce a ve b'yi topla
    ilk_toplam, ilk_elde = half_adder(a, b)

    # 2. adım: Çıkan toplamla, sağdan gelen eldeyi topla
    son_toplam, ikinci_elde = half_adder(ilk_toplam, gelen_elde)

    # 3. adım: İki işlemden herhangi birinde elde oluştuysa yeni elde 1 olur
    cikan_elde = OR(ilk_elde, ikinci_elde)

    return son_toplam, cikan_elde


# ============================================================
# 4. KULLANICIDAN GEÇERLİ 4-BİT SAYI ALMA FONKSİYONU
# ============================================================

def ikilik_sayi_al(mesaj):
    # Kullanıcı 4 haneli ve sadece 0-1'den oluşan bir sayı girene kadar sorar
    while True:
        sayi = input(mesaj).strip()

        if len(sayi) != 4:
            print("Hata: Lütfen tam 4 haneli bir sayı girin! (Örn: 1011)")
            continue

        gecerli = True
        for karakter in sayi:
            if karakter != "0" and karakter != "1":
                gecerli = False
                break

        if gecerli:
            return sayi
        else:
            print("Hata: Sadece 0 ve 1 rakamlarını kullanabilirsiniz!")


# ============================================================
# 5. ANA PROGRAM (4-BİT RIPPLE-CARRY SİMÜLATÖRÜ)
# ============================================================

def main():
    print("=== 4-Bit Tam Toplayıcı (Full Adder) Simülatörü ===")

    sayi1 = ikilik_sayi_al("1. sayıyı girin (4-bit, örn 1011): ")
    sayi2 = ikilik_sayi_al("2. sayıyı girin (4-bit, örn 0110): ")

    print("\n--- Adım Adım Toplama İşlemi ---")

    sonuc_bitleri = []  # Bulduğumuz sonuç bitlerini burada biriktireceğiz
    gelen_elde = 0      # En sağdaki basamakta başlangıçta elde yoktur, o yüzden 0

    # En sağdaki bitten (indeks 3) en soldaki bite (indeks 0) doğru tek tek git
    for i in range(3, -1, -1):
        bit1 = int(sayi1[i])
        bit2 = int(sayi2[i])

        # İki biti ve önceki basamaktan gelen eldeyi tam toplayıcıya ver
        basamak_toplami, cikan_elde = full_adder(bit1, bit2, gelen_elde)

        # Sağdan sola hesapladığımız için sonucu listenin en başına ekle
        sonuc_bitleri.insert(0, str(basamak_toplami))

        # O adımda ne olduğunu ekrana yazdır
        print(f"Basamak (indeks {i}): {bit1} ve {bit2} | Gelen Elde: {gelen_elde} -> Toplam: {basamak_toplami}, Çıkan Elde: {cikan_elde}")

        # Bu basamaktan çıkan elde, bir sonraki (soldaki) basamağın gelen eldesi olur
        gelen_elde = cikan_elde

    sonuc_4bit = "".join(sonuc_bitleri)

    print("\n--- SONUÇ ---")
    print(f"1. Sayı         :  {sayi1}")
    print(f"2. Sayı         :  {sayi2}")
    print(f"4-Bit Sonuç     :  {sonuc_4bit}")
    print(f"Taşma (Elde)    :  {gelen_elde}")

    if gelen_elde == 1:
        print(f"Nihai Sonuç     : {gelen_elde}{sonuc_4bit} (Taşma oluştu)")
    else:
        print(f"Nihai Sonuç     :  {sonuc_4bit}")


if __name__ == "__main__":
    main()