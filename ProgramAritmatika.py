import os

# Fungsi untuk mencetak garis
def garis(panjang = 60):
    print("=" * panjang)

# Fungsi Header
def header():
    os.system("cls" if os.name == "nt" else "clear")
    garis()
    print("{:^60}".format("Informatika - ITDA Yogyakarta"))
    print("{:^60}".format("Genap 2024/2025"))
    garis()
    print()
    print("{:^60}".format("PROGRAM ARITMATIKA"))
    print("{:^60}".format("=" * 30))
    print("{:^60}".format("VALERIAN AHMAD FAUZIAN"))
    input("Tekan tombol apa saja untuk melanjutkan.")

# Fungsi Menu
def menu():
    print("\nMENU ARITMATIKA")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Exit")
    return input("Pilih menu (1-5): ")

# Fungsi Operasi
def operasi(operator, a, b):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        if b == 0:
            return "Error (Pembagian dengan nol)"
        return a / b

# Fungsi main
def main():
    header()
    while True:
        pilihan = menu()
        if pilihan in ['1','2','3','4']:
            try:
                a = float(input("Masukkan angka pertama: "))
                b = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Input harus berupa angka!")
                continue
            
            simbol = ['+','-','*','/'][int(pilihan) - 1]
            hasil = operasi(simbol, a, b)
            print(f"Hasil dari {a} {simbol} {b} = {hasil}")
        elif pilihan == '5':
            print("Terima kasih telah menggunakan program ini!")
            input("Tekan tombol apa saja untuk melanjutkan.")
            break
        else: 
            print("Pilihan tidak valid, silahkan coba lagi(1-5).")

if __name__ == "__main__":
    main()