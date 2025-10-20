import os

class Mahasiswa:
    def __init__(self, nama, nim, prodi, sex, alamat, tgl_lahir, departemen, kabupaten, provinsi):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.sex = sex
        self.alamat = alamat
        self.tgl_lahir = tgl_lahir
        self.departemen = departemen
        self.kabupaten = kabupaten
        self.provinsi = provinsi
        self.data_file = 'data_mahasiswa.txt'

    def simpan_data(self):
        with open(self.data_file, 'a') as f:
            f.write(f"{self.nim},{self.nama},{self.prodi},{self.sex},{self.alamat},{self.tgl_lahir},{self.departemen},{self.kabupaten},{self.provinsi}\n")

    @classmethod
    def tampilkan_data(cls):
        if not os.path.exists(cls.data_file):
            print("Belum ada data mahasiswa.")
            return

        with open(cls.data_file, 'r') as f:
            for line in f:
                nim, nama, prodi, sex, alamat, tgl_lahir, departemen, kabupaten, provinsi = line.strip().split(',')
                mahasiswa = cls(nama, nim, prodi, sex, alamat, tgl_lahir, departemen, kabupaten, provinsi)
                print(f"NIM: {mahasiswa.nim}, Nama: {mahasiswa.nama}, Prodi: {mahasiswa.prodi}, Sex: {mahasiswa.sex}, Alamat: {mahasiswa.alamat}, Tanggal Lahir: {mahasiswa.tgl_lahir}, Departemen: {mahasiswa.departemen}, Kabupaten: {mahasiswa.kabupaten}, Provinsi: {mahasiswa.provinsi}")
