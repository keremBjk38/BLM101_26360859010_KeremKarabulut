# BLM101_26360859010_KeremKarabulut
# BLM101 — Sayısal Mantık ve Aritmetik Devreler (4-Bit Full Adder Simülatörü)

Bu proje, Bursa Teknik Üniversitesi Bilgisayar Mühendisliği Bölümü **BLM101 — Bilgisayar Mühendisliğine Giriş** dersi dönem projesi kapsamında hazırlanmıştır.

---

## Öğrenci Bilgileri
* **Ad Soyad:** Kerem Karabulut
* **Öğrenci Numarası:** 26360859010
* **Ders:** BLM101 — Bilgisayar Mühendisliğine Giriş
* **Grup:** 1. Grup (Son Hane: 0 ve 5)
* **Kitap Referansı:** J. Glenn Brookshear, Dennis Brylow — *Computer Science: An Overview*, Chapter 2 (Section 2.1: Computer Architecture — Gates and Circuits)

---

## Proje Konusu
**1. Proje — Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)**

Bu projenin amacı, Python'ın hazır `+` (toplama) operatörünü **hiç kullanmadan**, bilgisayar donanımındaki temel mantık kapılarını fonksiyon olarak modelleyerek iki adet 4-bitlik ikilik (binary) sayıyı toplayan bir dijital devre simülatörü geliştirmektir.

---

## Kurulum ve Çalıştırma
* **Gereksinimler:** Python 3.x (ekstra bir kütüphane kurulumu gerekmez)

Projeyi bilgisayarınızda çalıştırmak için terminali açıp proje klasörüne girdikten sonra aşağıdaki komutu çalıştırabilirsiniz:

```bash
python src/main.py
```

---

## Proje ve Algoritma Açıklaması

### 1. Kod Mimarisi ve Fonksiyonlar
Program, donanımdaki soyutlama katmanlarını birebir yansıtacak şekilde modüler fonksiyonlardan oluşur:

* **`AND(a, b)`:** Her iki giriş `1` olduğunda `1`, diğer tüm durumlarda `0` döndürür. Elde (carry) üretiminde kullanılır.
* **`OR(a, b)`:** Girişlerden en az biri `1` olduğunda `1`, ikisi de `0` olduğunda `0` döndürür. Elde sinyallerini birleştirmede kullanılır.
* **`NOT(a)`:** Tek girişli evirici kapıdır; `1` girişini `0`, `0` girişini `1` yapar.
* **`XOR(a, b)`:** Girişler birbirinden farklıysa `1`, aynıysa `0` döndürür. İkilik toplamanın basamak değerini (Sum) üretir.
* **`half_adder(a, b)`:** İki adet 1-bitlik sayıyı toplar. `XOR(a, b)` ile toplam bitini, `AND(a, b)` ile elde bitini hesaplayıp `(toplam, elde)` ikilisini döndürür.
* **`full_adder(a, b, cin)`:** İki adet `half_adder` ve bir adet `OR` kapısının birleşiminden oluşur. `a`, `b` bitleri ile bir önceki basamaktan gelen elde bitini (`cin`) toplayarak `(toplam, cout)` çıkışlarını üretir.

### 2. Çalışma Mantığı (4-Bit Ripple-Carry Adder)
1. **Girdi Alma:** Kullanıcıdan yalnızca `0` ve `1` karakterlerinden oluşan 4 haneli iki ikilik sayı alınır (örneğin `1011` ve `0110`).
2. **Başlangıç:** En sağdaki basamak (LSB) için başlangıç eldesi `carry = 0` olarak belirlenir.
3. **Döngü ve Elde Yayılımı:** Program indeksleri sağdan sola (`3, 2, 1, 0`) tarar. Her adımda ilgili bitler ve mevcut `carry` değeri `full_adder(a, b, cin)` fonksiyonuna gönderilir. Üretilen `cout` değeri bir sonraki basamağın `cin` girişine aktarılır.
4. **Çıktı ve Taşma (Overflow):** Her adımda oluşan ara toplam ve elde ekrana yazdırılır. Döngü sonunda 4-bitlik sonuç ve varsa 4-bit sınırını aşan nihai elde (`Cout`) kullanıcıya gösterilir.



## Depo (Repository) İçeriği
* `src/` — Python kaynak kodları
* `sunum.pdf` — Konu anlatım sunumu (28 sayfa)
* `README.md` — Proje dokümantasyonu
