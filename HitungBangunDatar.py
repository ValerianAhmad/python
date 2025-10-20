import os

#Fungsi Garis
def garis(panjang = 60):
    print("=" * panjang)
    
#Fungsi Validasi Titik Koma
def validasi_titik_koma(nilai):
    try:
        float(nilai)
        return True
    except ValueError:
        return False
    
#Fungsi Tunggu
def Tunggu():
    input("Tekan tombol enter untuk melanjutkan.\n")

#Fungsi Header
def Header():
    os.system("cls" if os.name == "nt" else "clear")
    garis()
    print("{:^60}".format("Informatika - ITD Adisutjipto Yogyakarta"))
    garis()
    print()
    print("{:^60}".format("Program Hitung Luas & Keliling Bangun Datar"))
    print("{:^60}".format("=" * 50))
    print("{:^60}".format("Valerian Ahmad Fauzian\n"))
    Tunggu()
    
# Fungsi Menu
def menu():
    print("{:^60}".format("MENU UTAMA"))
    garis()
    print("\n1. Luas Lingkaran")
    print("2. Luas Segitiga")
    print("3. Segitiga Sama Sisi")
    print("4. Segitiga Siku-Siku")
    print("5. Luas Persegi")
    print("6. Luas Persegi Panjang")
    print("7. Jajar Genjang")
    print("8. Belah Ketupat")
    print("9. Layang-layang")
    print("10. Trapesium")
    print("11. Segitiga Sembarang")
    print("12. Juring Lingkaran")
    print("13. Setengah Lingkaran")
    print("14. Segi Enam Beraturan")
    print("15. Keluar")
    return input("Pilih menu (1-15): ")

# Fungsi Luas & Keliling Lingkaran
def Lingkaran(radius):
    luas = 3.14 * radius * radius
    keliling = 2 * 3.14 * radius
    return luas, keliling

# Fungsi Luas & Keliling Persegi
def Persegi(sisi):
    luas = sisi * sisi
    keliling = 4 * sisi
    return luas, keliling

# Fungsi Luas & Keliling Persegi Panjang
def PersegiPanjang (panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

# Fungsi Luas & Keliling Segitiga
def Segitiga(alas, tinggi):
    s = ((alas / 2) ** 2 + tinggi ** 2) ** 0.5
    luas = 0.5 * alas * tinggi
    keliling = alas + tinggi + s
    return luas, keliling

# Fungsi Luas & Keliling Segitiga Sama Sisi
def SegitigaSamaSisi(sisi):
    luas = (0.5 * sisi * (sisi * (3 ** 0.5) / 2))
    keliling = 3 * sisi
    return luas, keliling

# Fungsi Luas & Keliling Segitiga Siku - Siku
def SegitigaSikuSiku(alas, tinggi):
    luas = 0.5 * alas * tinggi
    keliling = alas + tinggi + ((alas ** 2 + tinggi ** 2) ** 0.5)
    return luas, keliling

# Fungsi Luas & Keliling Jajar Genjang
def JajarGenjang(alas, tinggi):
    luas = alas * tinggi
    keliling = 2 * (alas + tinggi)
    return luas, keliling

# Fungsi Luas & Keliling Belah Ketupat
def BelahKetupat(diagonal1, diagonal2):
    s = ((diagonal1 / 2) ** 2 + (diagonal2 / 2) ** 2) ** 0.5
    luas = 0.5 * diagonal1 * diagonal2
    keliling = 4 * s
    return luas, keliling

# Fungsi Luas & Keliling Layang - Layang
def LayangLayang(diagonal1, diagonal2):
    s1 = ((diagonal1 / 2) ** 2 + (diagonal2 / 2) ** 2) ** 0.5
    s2 = ((diagonal1 / 2) ** 2 + (diagonal2 / 2) ** 0.5)  # kalau beda ukuran
    luas = 0.5 * diagonal1 * diagonal2
    keliling = 2 * s1 + 2 * s2
    return luas, keliling

# Fungsi Luas & Keliling Trapesium
def Trapesium(panjang1, panjang2, tinggi):
    luas = 0.5 * (panjang1 + panjang2) * tinggi
    keliling = (panjang1 + panjang2 + 2 * ((abs(panjang1 - panjang2) ** 2 + tinggi ** 2) ** 0.5))
    return luas, keliling

# Fungsi Luas & Keliling Segitiga Sembarang (HERON)
def SegitigaSembarang(a, b, c):
    s = (a + b + c) / 2
    luas = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    keliling = a + b + c
    return luas, keliling

# Fungsi Luas & Keliling Juring Lingkaran
def JuringLingkaran(radius, sudut):
    luas = (sudut / 360) * 3.14 * radius * radius
    keliling = (sudut / 360) * (2 * 3.14 * radius) + (2 * radius)
    return luas, keliling
    
# Fungsi Luas & Keliling Setengah Lingkaran
def SetengahLingkaran(radius):
    luas = (3.14 * radius * radius) / 2
    keliling = (3.14 * radius) + (2 * radius)
    return luas, keliling

# Fungsi Luas & Keliling Segi Enam Beraturan
def SegiEnamBeraturan(sisi):
    luas = (3 * (3 ** 0.5) * sisi * sisi) / 2
    keliling = 6 * sisi
    return luas, keliling

# Fungsi Utama
def main():
    header()
    while True:
        pilihan = menu()
        if pilihan == '1':
            print("=== Menghitung Luas & Keliling Lingkaran ===\n")
            radius = float(input("Masukkan jari-jari: "))
            luas, keliling = Lingkaran(radius)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Lingkaran"))
            garis()
            print(f"\nLuas Lingkaran     : {luas}")
            print(f"Keliling Lingkaran : {keliling}")
            Tunggu()
        elif pilihan == '2':
            print("=== Menghitung Luas & Keliling Segitiga ===\n")
            alas = float(input("Masukkan alas: "))
            tinggi = float(input("Masukkan tinggi: "))
            luas, keliling = Segitiga(alas, tinggi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Segitiga"))
            garis()
            print(f"\nLuas Segitiga     : {luas}")
            print(f"Keliling Segitiga : {keliling}")
            Tunggu()
        elif pilihan == '3':
            print("=== Menghitung Luas & Keliling Segitiga Sama Sisi ===\n")
            sisi = float(input("Masukkan sisi: "))
            luas, keliling = SegitigaSamaSisi(sisi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Segitiga Sama Sisi"))
            garis()
            print(f"\nLuas Segitiga Sama Sisi     : {luas}")
            print(f"Keliling Segitiga Sama Sisi : {keliling}")
            Tunggu()
        elif pilihan == '4':
            print("=== Menghitung Luas & Keliling Segitiga Siku-siku ===\n")
            alas = float(input("Masukkan alas: "))
            tinggi = float(input("Masukkan tinggi: "))
            luas, keliling = SegitigaSikuSiku(alas, tinggi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Segitiga Siku-Siku"))
            garis()
            print(f"\nLuas Segitiga Siku-Siku     : {luas}")
            print(f"Keliling Segitiga Siku-Siku : {keliling}")
            Tunggu()
        elif pilihan == '5':
            print("=== Menghitung Luas & Keliling Persegi ===\n")
            sisi = float(input("Masukkan sisi: "))
            luas, keliling = Persegi(sisi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Persegi"))
            garis()
            print(f"\nLuas Persegi     : {luas}")
            print(f"Keliling Persegi : {keliling}")
            Tunggu()
        elif pilihan == '6':
            print("=== Menghitung Luas & Keliling Persegi Panjang ===\n")
            panjang = float(input("Masukkan panjang: "))
            lebar = float(input("Masukkan lebar: "))
            luas, keliling = PersegiPanjang(panjang, lebar)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Persegi Panjang"))
            garis()
            print(f"\nLuas Persegi Panjang     : {luas}")
            print(f"Keliling Persegi Panjang : {keliling}")
            Tunggu()
        elif pilihan == '7':
            print("=== Menghitung Luas & Keliling Jajar Genjang ===\n")
            alas = float(input("Masukkan alas: "))
            tinggi = float(input("Masukkan tinggi: "))
            luas, keliling = JajarGenjang(alas, tinggi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Jajar Genjang"))
            garis()
            print(f"\nLuas Jajar Genjang     : {luas}")
            print(f"Keliling Jajar Genjang : {keliling}")
            Tunggu()
        elif pilihan == '8':
            print("=== Menghitung Luas & Keliling Belah Ketupat  ===\n")
            diagonal1 = float(input("Masukkan diagonal 1: "))
            diagonal2 = float(input("Masukkan diagonal 2: "))
            luas, keliling = BelahKetupat(diagonal1, diagonal2)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Belah Ketupat"))
            garis()
            print(f"\nLuas Belah Ketupat     : {luas}")
            print(f"Keliling Belah Ketupat : {keliling}")
            Tunggu()
        elif pilihan == '9':
            print("=== Menghitung Luas & Keliling Layang-layang ===\n")
            diagonal1 = float(input("Masukkan diagonal 1: "))
            diagonal2 = float(input("Masukkan diagonal 2: "))
            luas, keliling = LayangLayang(diagonal1, diagonal2)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Layang-Layang"))
            garis()
            print(f"\nLuas Layang-Layang     : {luas}")
            print(f"Keliling Layang-Layang : {keliling}")
            Tunggu()
        elif pilihan == '10':
            print("=== Menghitung Luas & Keliling Trapesium ===\n")
            panjang1 = float(input("Masukkan panjang 1: "))
            panjang2 = float(input("Masukkan panjang 2: "))
            tinggi = float(input("Masukkan tinggi: "))
            luas, keliling = Trapesium(panjang1, panjang2, tinggi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Trapesium"))
            garis()
            print(f"\nLuas Trapesium     : {luas}")
            print(f"Keliling Trapesium : {keliling}")
            Tunggu()
        elif pilihan == '11':
            print("=== Menghitung Luas & Keliling Segitiga Sembarang ===\n")
            a = float(input("Masukkan sisi 1: "))
            b = float(input("Masukkan sisi 2: "))
            c = float(input("Masukkan sisi 3: "))
            luas, keliling = SegitigaSembarang(a, b, c)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Segitiga Sembarang"))
            garis()
            print(f"\nLuas Segitiga Sembarang     : {luas}")
            print(f"Keliling Segitiga Sembarang : {keliling}")
            Tunggu()
        elif pilihan == '12':
            print("=== Menghitung Luas & Keliling Juring Lingkaran ===\n")
            jari_jari = float(input("Masukkan jari-jari: "))
            sudut = float(input("Masukkan sudut (dalam derajat): "))
            luas, keliling = JuringLingkaran(jari_jari, sudut)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Juring Lingkaran"))
            garis()
            print(f"\nLuas Juring Lingkaran     : {luas}")
            print(f"Keliling Juring Lingkaran : {keliling}")
            Tunggu()
        elif pilihan == '13':
            print("=== Menghitung Luas & Keliling Setengah Lingkaran ===\n")
            jari_jari = float(input("Masukkan jari-jari: "))
            luas, keliling = SetengahLingkaran(jari_jari)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Setengah Lingkaran"))
            garis()
            print(f"\nLuas Setengah Lingkaran     : {luas}")
            print(f"Keliling Setengah Lingkaran : {keliling}")
            Tunggu()
        elif pilihan == '14':
            print("=== Menghitung Luas & Keliling Segi Enam Beraturan ===\n")
            sisi = float(input("Masukkan panjang sisi: "))
            luas, keliling = SegiEnamBeraturan(sisi)
            print()
            print("{:^60}".format("Hasil Luas & Keliling Segi Enam Beraturan"))
            garis()
            print(f"\nLuas Segi Enam Beraturan   : {luas}")
            print(f"Keliling Segi Enam Beraturan : {keliling}")
            Tunggu()
        elif pilihan == '15':
            print("\nTerima kasih telah menggunakan program ini!")
            Tunggu()
            break
        else:
            print("Opsi tidak valid.")
            print("Pilih opsi dari 1-15!")
            Tunggu()

if __name__ == "__main__":
    main()