def hitung_win_rate():
    """
    Fungsi utama untuk menghitung win rate yang diinginkan di Mobile Legends.
    """
    print("=" * 40)
    print("Kalkulator Win Rate Mobile Legends")
    print("=" * 40)

while True:
    try:
        total_match = int(input("Masukkan total pertandingan anda: "))
        if total_match < 0:
            print("Jumlah pertangingan tidak boleh 0. Coba lagi.")
            continue
        break
    except ValueError:
        print("Input tidak valid! Harap masukkan angka.")
        
    while True:
        try:
            win_rate_diinginkan = float(input("Masukkan Win Rate anda saat ini (%): "))
            if not 0 <= win_rate_saat_ini <= 100:
                print("Win Rate harus di antara 0 dan 100. Coba lagi.")
                continue
            break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")
            
    while True:
        try:
            win_rate_saat_ini = float(input("Masukkan Win Rate yang anda inginkan (%): "))
            if not 0 <= win_rate_diinginkan <= 100:
                print("Win rate yang diinginkan harus di antara 0 dan 100.")
                continue
            if win_rate_diinginkan <= win_rate_saat_ini:
                print("Win rate yang diinginkan harus lebih tinggi dari win rate saat ini.")
                continue
            break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")
    # Kalkulasi
    total_kemenangan_saat_ini = (win_rate_saat_ini / 100) * total_match

    # Rumus untuk mencari jumlah match yang harus dimenangkan tanpa kalah
    # (Total Kemenangan + X) / (Total Match + X) * 100 = Win Rate Diinginkan
    # Setelah disederhanakan, rumusnya menjadi seperti di bawah
    try:
        pertandingan_yang_dibutuhkan = (
            (win_rate_diinginkan / 100 * total_match) - total_kemenangan_saat_ini
        ) / (1 - (win_rate_diinginkan / 100))
    except ZeroDivisionError:
        print("\nTidak mungkin mencapai win rate 100% jika sudah pernah kalah.")
        def hitung_win_rate():
            """
            Fungsi utama untuk menghitung win rate yang diinginkan di Mobile Legends.
            """
            print("=" * 40)
            print("Kalkulator Win Rate Mobile Legends")
            print("=" * 40)

            while True:
                # Input total pertandingan
                try:
                    total_match = int(input("Masukkan total pertandingan anda: "))
                    if total_match <= 0:
                        print("Jumlah pertandingan harus lebih dari 0. Coba lagi.")
                        continue
                except ValueError:
                    print("Input tidak valid! Harap masukkan angka.")
                    continue

                # Input win rate saat ini
                try:
                    win_rate_saat_ini = float(input("Masukkan Win Rate anda saat ini (%): "))
                    if not 0 <= win_rate_saat_ini <= 100:
                        print("Win Rate harus di antara 0 dan 100. Coba lagi.")
                        continue
                except ValueError:
                    print("Input tidak valid! Harap masukkan angka.")
                    continue

                # Input win rate yang diinginkan
                try:
                    win_rate_diinginkan = float(input("Masukkan Win Rate yang anda inginkan (%): "))
                    if not 0 <= win_rate_diinginkan <= 100:
                        print("Win rate yang diinginkan harus di antara 0 dan 100.")
                        continue
                    if win_rate_diinginkan <= win_rate_saat_ini:
                        print("Win rate yang diinginkan harus lebih tinggi dari win rate saat ini.")
                        continue
                except ValueError:
                    print("Input tidak valid! Harap masukkan angka.")
                    continue

                # Kalkulasi
                total_kemenangan_saat_ini = (win_rate_saat_ini / 100) * total_match

                # Rumus untuk mencari jumlah match yang harus dimenangkan tanpa kalah
                # (Total Kemenangan + X) / (Total Match + X) * 100 = Win Rate Diinginkan
                try:
                    pertandingan_yang_dibutuhkan = (
                        (win_rate_diinginkan / 100 * total_match) - total_kemenangan_saat_ini
                    ) / (1 - (win_rate_diinginkan / 100))
                except ZeroDivisionError:
                    print("\nTidak mungkin mencapai win rate 100% jika sudah pernah kalah.")
                    continue

                if pertandingan_yang_dibutuhkan < 0:
                    print("\nAnda sudah melampaui target win rate yang diinginkan!")
                else:
                    print("-" * 40)
                    print(f"\nUntuk mencapai win rate {win_rate_diinginkan:.2f}%,")
                    print(f"Anda membutuhkan sekitar {int(round(pertandingan_yang_dibutuhkan))} kemenangan beruntun (tanpa kalah).")
                    print("-" * 40)

                break


        if __name__ == "__main__":
            hitung_win_rate()

    if pertandingan_yang_dibutuhkan < 0:
         print("\nAnda sudah melampaui target win rate yang diinginkan!")
    else:
        print("-" * 40)
        print(f"\nUntuk mencapai win rate {win_rate_diinginkan:.2f}%,")
        print(f"Anda membutuhkan sekitar {int(round(pertandingan_yang_dibutuhkan))} kemenangan beruntun (tanpa kalah).")
        print("-" * 40)


if __name__ == "__main__":
    hitung_win_rate()
