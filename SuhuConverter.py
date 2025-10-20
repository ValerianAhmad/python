import os
import tkinter as tk
from tkinter import ttk

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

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
    print("{:^60}".format("PROGRAM SUHU CONVERTER"))
    print("{:^60}".format("=" * 30))
    print("{:^60}".format("VALERIAN AHMAD FAUZIAN"))
    input("Tekan tombol apa saja untuk melanjutkan.")

# Fungsi Menu
def menu():
    print("\nMENU UTAMA")
    print("\n=== SUHU CONVERTER ===")
    print("\n")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")
    return input("Pilih menu (1-3): ")

def main(): 
    header()
    while True:
        pilihan = menu()
        if pilihan == '1':
            celsius = float(input("Masukkan suhu dalam Celsius: "))
            fahrenheit = celsius_to_fahrenheit(celsius)
            print(f"{celsius}°C = {fahrenheit}°F")
        elif pilihan == '2':
            fahrenheit = float(input("Masukkan suhu dalam Fahrenheit: "))
            celsius = fahrenheit_to_celsius(fahrenheit)
            print(f"{fahrenheit}°F = {celsius}°C")
            print("Fahrenheit: ", f"{fahrenheit}°F")
            print("Celsius: ", f"{celsius}°C")
        elif pilihan == '3':
            print("Terima kasih telah menggunakan program ini!")
            input("Tekan tombol apa saja untuk melanjutkan.")
            break
        else:
            print("Opsi tidak valid.")
            input("Tekan tombol apa saja untuk melanjutkan.")

def convert():
    celcius = float(entry_celsius.get())
    fahrenheit = celcius * 9/5 + 32
    label_result.config(text=f"Hasil: {fahrenheit:.2f} °F")
    
root = tk.Tk()
root.title("Konversi Suhu Celsius ke Fahrenheit")

frame = ttk.Frame(root, padding=20)
frame.grid()

label_celsius = ttk.Label(frame, text="Celsius:")
label_celsius.grid(column=0, row=0, sticky=tk.W)

entry_celsius = ttk.Entry(frame)
entry_celsius.grid(column=1, row=0)

button_convert = ttk.Button(frame, text="Konversi", command=convert)
button_convert.grid(column=0, row=1, columnspan=2, pady=10)

label_result = ttk.Label(frame, text="Hasil: ")
label_result.grid(column=0, row=2, columnspan=2)

root.mainloop()

if __name__ == "__main__":  
    main()