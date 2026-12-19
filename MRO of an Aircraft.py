# ===== PROGRAM MRO AIRCRAFT (Maintenance, Repair, Overhaul) =====

# ---------- DATA ----------
daftar_pesawat = []
riwayat_servis = []
riwayat_pakai = []

stok = {"Ban": 10, "Oli mesin": 20, "Filter udara": 15, "Lampu navigasi": 8}

harga = {"Ban": 15000000, "Oli mesin": 2000000,
         "Filter udara": 3500000, "Lampu navigasi": 1200000}

jenis_servis = {
    "1": ("Pemeriksaan rutin", 5000000),
    "2": ("Perbaikan", 12000000),
    "3": ("Overhaul", 50000000),
}

daftar_status = ["Menunggu", "Dikerjakan", "Selesai"]


# ---------- FUNGSI BANTUAN ----------
def rupiah(angka):
    teks = str(angka)
    hasil = ""
    hitung = 0
    for huruf in reversed(teks):
        if hitung == 3:
            hasil = "." + hasil
            hitung = 0
        hasil = huruf + hasil
        hitung = hitung + 1
    return "Rp" + hasil


def cari_pesawat(registrasi):
    for pesawat in daftar_pesawat:
        if pesawat["registrasi"] == registrasi:
            return pesawat
    return None


def minta_angka(pertanyaan):
    while True:
        jawaban = input(pertanyaan)
        if jawaban.isdigit() and int(jawaban) > 0:
            return int(jawaban)
        print("  Masukkan angka bulat lebih dari 0.")


# ---------- DATA PESAWAT ----------
def tambah_data():
    print("\n--- Tambah Data Pesawat ---")
    registrasi = input("Nomor registrasi (contoh PK-ABC): ").upper()
    if registrasi == "":
        print("Nomor registrasi tidak boleh kosong.")
        return
    if cari_pesawat(registrasi) is not None:
        print("Pesawat itu sudah terdaftar.")
        return
    tipe = input("Tipe pesawat (contoh Boeing 737): ")
    jam = minta_angka("Total jam terbang: ")
    pesawat = {"registrasi": registrasi, "tipe": tipe,
               "jam_terbang": jam, "status": "Menunggu"}
    daftar_pesawat.append(pesawat)
    print("Data pesawat", registrasi, "berhasil ditambahkan.")


def lihat_daftar():
    print("\n--- Daftar Pesawat ---")
    if len(daftar_pesawat) == 0:
        print("Belum ada data pesawat.")
        return
    nomor = 1
    for p in daftar_pesawat:
        print(nomor, ".", p["registrasi"], "|", p["tipe"],
              "|", p["jam_terbang"], "jam |", p["status"])
        nomor = nomor + 1


# ---------- PERAWATAN ----------
def catat_servis():
    print("\n--- Catat Servis ---")
    registrasi = input("Nomor registrasi pesawat: ").upper()
    if cari_pesawat(registrasi) is None:
        print("Pesawat tidak ditemukan. Tambahkan datanya dulu.")
        return
    print("Jenis servis:")
    for nomor in jenis_servis:
        nama = jenis_servis[nomor][0]
        biaya = jenis_servis[nomor][1]
        print(" ", nomor, "-", nama, "(", rupiah(biaya), ")")
    pilihan = input("Pilih jenis servis: ")
    if pilihan not in jenis_servis:
        print("Pilihan tidak valid.")
        return
    nama = jenis_servis[pilihan][0]
    biaya = jenis_servis[pilihan][1]
    riwayat_servis.append({"registrasi": registrasi, "jenis": nama, "biaya": biaya})
    cari_pesawat(registrasi)["status"] = "Dikerjakan"
    print("Servis", nama, "untuk", registrasi, "dicatat. Status: Dikerjakan.")


def ubah_status():
    print("\n--- Ubah Status ---")
    registrasi = input("Nomor registrasi pesawat: ").upper()
    pesawat = cari_pesawat(registrasi)
    if pesawat is None:
        print("Pesawat tidak ditemukan.")
        return
    print("Status sekarang:", pesawat["status"])
    nomor = 1
    for s in daftar_status:
        print(" ", nomor, "-", s)
        nomor = nomor + 1
    pilihan = input("Pilih status baru (1-3): ")
    if pilihan in ["1", "2", "3"]:
        pesawat["status"] = daftar_status[int(pilihan) - 1]
        print("Status diubah menjadi", pesawat["status"])
    else:
        print("Pilihan tidak valid.")


# ---------- SUKU CADANG ----------
def cek_stok():
    print("\n--- Stok Suku Cadang ---")
    for nama in stok:
        peringatan = ""
        if stok[nama] <= 3:
            peringatan = "  <-- STOK MENIPIS"
        print(nama, ":", stok[nama], "buah |", rupiah(harga[nama]), peringatan)


def pakai_stok():
    print("\n--- Pakai Suku Cadang ---")
    registrasi = input("Nomor registrasi pesawat: ").upper()
    if cari_pesawat(registrasi) is None:
        print("Pesawat tidak ditemukan.")
        return
    nama = input("Nama suku cadang: ")
    if nama not in stok:
        print("Suku cadang tidak ada di gudang.")
        return
    jumlah = minta_angka("Jumlah yang dipakai: ")
    if jumlah > stok[nama]:
        print("Stok tidak cukup. Sisa stok:", stok[nama])
        return
    stok[nama] = stok[nama] - jumlah
    total = jumlah * harga[nama]
    riwayat_pakai.append({"registrasi": registrasi, "komponen": nama,
                          "jumlah": jumlah, "biaya": total})
    print("Dipakai", jumlah, nama, "untuk", registrasi, "- biaya", rupiah(total))


# ---------- LAPORAN ----------
def hitung_total(registrasi):
    jasa = 0
    for s in riwayat_servis:
        if s["registrasi"] == registrasi:
            jasa = jasa + s["biaya"]
    suku_cadang = 0
    for p in riwayat_pakai:
        if p["registrasi"] == registrasi:
            suku_cadang = suku_cadang + p["biaya"]
    return jasa, suku_cadang


def hitung_biaya():
    print("\n--- Hitung Biaya ---")
    registrasi = input("Nomor registrasi pesawat: ").upper()
    if cari_pesawat(registrasi) is None:
        print("Pesawat tidak ditemukan.")
        return
    jasa, suku_cadang = hitung_total(registrasi)
    print("Biaya jasa servis  :", rupiah(jasa))
    print("Biaya suku cadang  :", rupiah(suku_cadang))
    print("TOTAL              :", rupiah(jasa + suku_cadang))


def cetak_laporan():
    print("\n==============================")
    print("   LAPORAN PERAWATAN PESAWAT")
    print("==============================")
    if len(daftar_pesawat) == 0:
        print("Belum ada data.")
        return
    total_semua = 0
    for p in daftar_pesawat:
        jasa, suku_cadang = hitung_total(p["registrasi"])
        total = jasa + suku_cadang
        total_semua = total_semua + total
        print(p["registrasi"], "(", p["tipe"], ") -", p["status"])
        print("   Biaya:", rupiah(total))
    print("------------------------------")
    print("Jumlah pesawat :", len(daftar_pesawat))
    print("Total biaya    :", rupiah(total_semua))


# ---------- MENU UTAMA ----------
def tampilkan_selamat_datang():
    print("=" * 46)
    print("*" + " " * 44 + "*")
    print("*" + "SELAMAT DATANG".center(44) + "*")
    print("*" + "di Sistem MRO Aircraft".center(44) + "*")
    print("*" + "Maintenance - Repair - Overhaul".center(44) + "*")
    print("*" + " " * 44 + "*")
    print("=" * 46)


def tampilkan_menu():
    print("\n===== MRO AIRCRAFT =====")
    print("1. Tambah data pesawat")
    print("2. Lihat daftar pesawat")
    print("3. Catat servis")
    print("4. Ubah status pesawat")
    print("5. Cek stok suku cadang")
    print("6. Pakai suku cadang")
    print("7. Hitung biaya pesawat")
    print("8. Cetak laporan")
    print("0. Keluar")


def jalankan_program():
    tampilkan_selamat_datang()
    jalan = True
    while jalan:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_daftar()
        elif pilihan == "3":
            catat_servis()
        elif pilihan == "4":
            ubah_status()
        elif pilihan == "5":
            cek_stok()
        elif pilihan == "6":
            pakai_stok()
        elif pilihan == "7":
            hitung_biaya()
        elif pilihan == "8":
            cetak_laporan()
        elif pilihan == "0":
            jalan = False
        else:
            print("Menu tidak dikenal, coba lagi.")
    print("\nTerima kasih. Program selesai.")


jalankan_program()