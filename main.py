# ==============================================================================
# PROYEK UAS ALGORITMA PEMROGRAMAN: SISTEM SELEKSI PENERIMAAN BEASISWA
# Aturan: Python murni tanpa import/library tambahan
# Kriteria Layak: IPK >= 3.25 AND Penghasilan Ortu < Rp 3.000.000 AND Bukti SAH
# Penentuan Penerima: Peringkat teratas sesuai KUOTA BEASISWA (selebihnya CADANGAN)
# Skema Benefit:
#   - Skor >= 85.0 (LOLOS) -> Beasiswa Penuh   (Rp6.000.000/smt: UKT 100% + Uang Saku)
#   - Skor <  85.0 (LOLOS) -> Beasiswa Parsial (Rp3.500.000/smt: UKT 50% + Biaya Buku)
# ==============================================================================

# 1. STRUKTUR DATA (Parallel List dengan 5 data awal sesuai ketentuan UAS)
list_nim = ["260101", "260102", "260103", "260104", "260105"]
list_nama = ["Andi Pratama", "Siti Aminah", "Budi Santoso", "Dewi Lestari", "Rizky Ramadhan"]
list_ipk = [3.65, 3.80, 3.10, 3.45, 3.90]
list_penghasilan = [2500000, 1800000, 2200000, 4500000, 2900000]
list_bukti = [
    "Slip Gaji (SG-001) [SAH]",
    "SKTM (SKTM-002) [SAH]",
    "Slip Gaji (SG-003) [SAH]",
    "Slip Gaji (SG-004) [SAH]",
    "RT/RW (SKP-005) [SAH]",
]
list_skor = [78.0, 88.0, 0.0, 0.0, 79.0]
list_status = ["LOLOS", "LOLOS", "TIDAK LOLOS", "TIDAK LOLOS", "LOLOS"]
list_benefit = [
    "Parsial (Rp3.500.000)",
    "Penuh (Rp6.000.000)",
    "-",
    "-",
    "Parsial (Rp3.500.000)",
]
list_catatan = [
    "Memenuhi seluruh syarat",
    "Memenuhi seluruh syarat",
    "IPK < 3.25",
    "Penghasilan >= Rp3.000.000",
    "Memenuhi seluruh syarat",
]

# Kuota maksimal penerima beasiswa (dapat diubah melalui menu)
kuota_beasiswa = 3
NOMINAL_PENUH = 6000000
NOMINAL_PARSIAL = 3500000


# ==============================================================================
# MODUL ORANG 1: TAMPIL DATA, INPUT, VALIDASI & MENU UTAMA
# ==============================================================================
def potong_teks(teks, maks):
    if len(teks) > maks:
        return teks[: maks - 3] + "..."
    return teks


def tampilkan_data():
    perbarui_status_kuota()
    garis = "=" * 130
    print("\n" + garis)
    print(
        f"{'No':<4} {'NIM':<9} {'Nama Mahasiswa':<20} {'IPK':<6} "
        f"{'Penghasilan':<14} {'Bukti Penghasilan':<27} {'Skor':<6} {'Status':<12} {'Benefit (/smt)'}"
    )
    print(garis)

    jml_lolos = 0
    jml_cadangan = 0
    jml_tidak = 0
    jml_gugur = 0

    for i in range(len(list_nim)):
        nama_tampil = potong_teks(list_nama[i], 19)
        bukti_tampil = potong_teks(list_bukti[i], 26)
        print(
            f"{i+1:<4} {list_nim[i]:<9} {nama_tampil:<20} "
            f"{list_ipk[i]:<6.2f} Rp{list_penghasilan[i]:<12,} "
            f"{bukti_tampil:<27} {list_skor[i]:<6.1f} {list_status[i]:<12} {list_benefit[i]}"
        )
        if list_status[i] == "LOLOS":
            jml_lolos += 1
        elif list_status[i] == "CADANGAN":
            jml_cadangan += 1
        elif list_status[i] == "GUGUR":
            jml_gugur += 1
        else:
            jml_tidak += 1

    print(garis)
    print(
        f"Keterangan: Kuota = {kuota_beasiswa} Penerima "
        f"({jml_lolos} LOLOS, {jml_cadangan} CADANGAN, {jml_tidak} TIDAK LOLOS, {jml_gugur} GUGUR)"
    )


def kode_bukti_sudah_ada(kode):
    penanda = f"({kode.upper()})"
    for bukti in list_bukti:
        if penanda in bukti.upper():
            return True
    return False


def input_bukti_penghasilan():
    print("\nPilih Bukti Penghasilan:")
    print("  (Fungsi nomor dokumen: jejak audit berkas, anti-duplikasi, & pencarian di Menu 3)")
    print("  1. Slip Gaji        (Contoh nomor: SG-006)")
    print("  2. SKTM             (Contoh nomor: SKTM-006)")
    print("  3. Surat Ket. RT/RW (Contoh nomor: SKP-006)")
    print("  4. Tidak Ada")

    jenis_map = {
        "1": "Slip Gaji",
        "2": "SKTM",
        "3": "RT/RW",
    }

    while True:
        pilih_bukti = input("Pilihan bukti (1-4): ").strip()
        if pilih_bukti == "4":
            return "Tidak Ada"
        if pilih_bukti in jenis_map:
            jenis = jenis_map[pilih_bukti]
            break
        print("[!] Pilihan tidak valid! Masukkan angka 1 sampai 4.")

    while True:
        kode = input("Masukkan Nomor/Kode Dokumen (4-15 karakter, wajib ada angka): ").strip().upper()
        if len(kode) < 4 or len(kode) > 15:
            print("[!] Nomor dokumen harus terdiri dari 4 sampai 15 karakter!")
            continue

        karakter_valid = True
        ada_angka = False
        for ch in kode:
            if ch.isdigit():
                ada_angka = True
            if not (ch.isalnum() or ch in "-/_"):
                karakter_valid = False
                break

        if not karakter_valid or not ada_angka:
            print("[!] Nomor dokumen hanya boleh huruf, angka, '-', '/', '_' dan wajib mengandung angka!")
            continue

        if kode_bukti_sudah_ada(kode):
            print(f"[!] Nomor dokumen '{kode}' sudah pernah digunakan pendaftar lain!")
            continue

        break

    # Tahap verifikasi panitia terhadap kesesuaian bukti penghasilan
    while True:
        verif = input("Hasil verifikasi panitia - apakah bukti sesuai & sah? (y/n): ").strip().lower()
        if verif == "y":
            return f"{jenis} ({kode}) [SAH]"
        if verif == "n":
            return f"{jenis} ({kode}) [DITOLAK]"
        print("[!] Masukkan 'y' jika bukti sah/sesuai, atau 'n' jika bukti ditolak.")


def tambah_pendaftar():
    print("\n--- INPUT DATA PENDAFTAR BARU ---")

    # Validasi NIM (hanya angka, panjang 4-15 digit, tidak boleh duplikat)
    while True:
        nim = input("Masukkan NIM (angka saja): ").strip()
        if not nim.isdigit() or len(nim) < 4 or len(nim) > 15:
            print("[!] NIM harus berupa angka (4-15 digit) dan tidak boleh kosong!")
        elif nim in list_nim:
            print(f"[!] NIM '{nim}' sudah terdaftar!")
        else:
            break

    # Validasi Nama (tidak boleh kosong, hanya huruf/spasi/tanda baca nama, wajib ada huruf)
    while True:
        nama_mentah = input("Masukkan Nama Lengkap: ").strip()
        nama = " ".join(nama_mentah.split())
        nama_valid = nama != ""
        ada_huruf = False
        for ch in nama:
            if ch.isalpha():
                ada_huruf = True
            elif ch not in " .'-":
                nama_valid = False
                break
        if nama_valid and ada_huruf:
            break
        print("[!] Nama tidak valid! Gunakan huruf dan tidak boleh kosong atau berisi angka.")

    # Validasi IPK (angka desimal 0.00 - 4.00 dengan try-except)
    while True:
        try:
            ipk = float(input("Masukkan IPK (0.00 - 4.00): "))
            if 0.0 <= ipk <= 4.0:
                break
            print("[!] IPK harus berada di rentang 0.00 sampai 4.00!")
        except ValueError:
            print("[!] Input tidak valid! Masukkan angka desimal (contoh: 3.50).")

    # Validasi Penghasilan Orang Tua (angka bulat >= 0 dengan try-except)
    while True:
        try:
            penghasilan = int(input("Masukkan Penghasilan Ortu (contoh: 2500000): "))
            if penghasilan >= 0:
                break
            print("[!] Penghasilan tidak boleh bernilai negatif!")
        except ValueError:
            print("[!] Input tidak valid! Masukkan angka bulat tanpa titik/koma.")

    # Validasi & Verifikasi Bukti Penghasilan Orang Tua
    bukti = input_bukti_penghasilan()

    # Memanggil fungsi hitung_seleksi() milik Orang 2
    skor, status_awal, alasan = hitung_seleksi(ipk, penghasilan, bukti)

    # Menyimpan semua data baru ke masing-masing list (.append)
    list_nim.append(nim)
    list_nama.append(nama)
    list_ipk.append(ipk)
    list_penghasilan.append(penghasilan)
    list_bukti.append(bukti)
    list_skor.append(skor)
    list_status.append(status_awal)
    list_benefit.append("-")
    list_catatan.append(alasan)

    # Evaluasi ulang status & benefit seluruh pendaftar sesuai kuota beasiswa
    perbarui_status_kuota()
    status_akhir = list_status[-1]
    benefit_akhir = list_benefit[-1]

    print(f"\n[✓] Data {nama} berhasil ditambahkan!")
    print(f"    Bukti         -> {bukti}")
    if status_akhir == "TIDAK LOLOS":
        print(f"    Hasil Seleksi -> Skor: {skor} | Status: {status_akhir} ({alasan})")
    elif status_akhir == "CADANGAN":
        print(
            f"    Hasil Seleksi -> Skor: {skor} | Status: {status_akhir} "
            f"(Memenuhi syarat, menunggu kuota {kuota_beasiswa})"
        )
    else:
        print(f"    Hasil Seleksi -> Skor: {skor} | Status: {status_akhir} | Benefit: {benefit_akhir}")


# ==============================================================================
# MODUL ORANG 2: LOGIKA SELEKSI, KUOTA, BENEFIT & LAPORAN REKAPITULASI
# ==============================================================================
def tingkat_prioritas(idx):
    """Tier urutan: 2 = aktif memenuhi syarat, 1 = TIDAK LOLOS, 0 = GUGUR."""
    if list_status[idx] == "GUGUR":
        return 0
    if list_skor[idx] > 0:
        return 2
    return 1


def lebih_unggul(idx_a, idx_b):
    """Mengembalikan True jika pendaftar idx_a lebih unggul daripada idx_b.
    Urutan prioritas: (1) Tier aktif, (2) Skor tertinggi, (3) IPK tertinggi, (4) Penghasilan terendah.
    """
    tier_a = tingkat_prioritas(idx_a)
    tier_b = tingkat_prioritas(idx_b)
    if tier_a != tier_b:
        return tier_a > tier_b
    if list_skor[idx_a] != list_skor[idx_b]:
        return list_skor[idx_a] > list_skor[idx_b]
    if list_ipk[idx_a] != list_ipk[idx_b]:
        return list_ipk[idx_a] > list_ipk[idx_b]
    return list_penghasilan[idx_a] < list_penghasilan[idx_b]


def tentukan_benefit(skor, status):
    """Menentukan kategori ringkas dan nominal benefit beasiswa per semester."""
    if status == "LOLOS":
        if skor >= 85.0:
            return "Penuh (Rp6.000.000)", NOMINAL_PENUH
        return "Parsial (Rp3.500.000)", NOMINAL_PARSIAL
    if status == "CADANGAN":
        return "Menunggu Kuota", 0
    return "-", 0


def deskripsi_benefit_lengkap(skor, status):
    """Mengembalikan penjelasan lengkap benefit untuk ditampilkan di Laporan Rekapitulasi."""
    if status == "LOLOS":
        if skor >= 85.0:
            return "Beasiswa Penuh - Rp6,000,000/smt (Bantuan UKT 100% + Uang Saku)"
        return "Beasiswa Parsial - Rp3,500,000/smt (Bantuan UKT 50% + Biaya Buku)"
    if status == "CADANGAN":
        estimasi = "Beasiswa Penuh (Rp6,000,000/smt)" if skor >= 85.0 else "Beasiswa Parsial (Rp3,500,000/smt)"
        return f"Menunggu kuota aktif (estimasi {estimasi} jika naik menjadi LOLOS)"
    if status == "GUGUR":
        return "Dicabut / Tidak menerima benefit"
    return "Tidak menerima benefit"


def hitung_seleksi(ipk, penghasilan, bukti):
    bukti_sah = bukti.endswith("[SAH]")
    # Operator Perbandingan (>=, <) & Operator Logika (and)
    if ipk >= 3.25 and penghasilan < 3000000 and bukti_sah:
        status = "LOLOS"
        # Operator Aritmatika (*, +, -, /) untuk menghitung skor pemeringkatan
        skor = round((ipk * 20) + ((3000000 - penghasilan) / 100000), 1)
        alasan = "Memenuhi seluruh syarat"
    else:
        status = "TIDAK LOLOS"
        skor = 0.0
        daftar_alasan = []
        if ipk < 3.25:
            daftar_alasan.append("IPK < 3.25")
        if penghasilan >= 3000000:
            daftar_alasan.append("Penghasilan >= Rp3.000.000")
        if bukti == "Tidak Ada":
            daftar_alasan.append("Tanpa bukti penghasilan")
        elif bukti.endswith("[DITOLAK]"):
            daftar_alasan.append("Bukti penghasilan ditolak panitia")
        alasan = ", ".join(daftar_alasan)
    return skor, status, alasan


def perbarui_status_kuota():
    """Menentukan status LOLOS, CADANGAN, TIDAK LOLOS (mempertahankan GUGUR) beserta benefitnya."""
    indeks_layak = []
    for i in range(len(list_nim)):
        if list_status[i] == "GUGUR":
            list_benefit[i] = "-"
        elif list_skor[i] > 0:
            indeks_layak.append(i)
        else:
            list_status[i] = "TIDAK LOLOS"
            list_benefit[i] = "-"

    # Urutkan indeks_layak dari peringkat tertinggi ke terendah (Bubble Sort)
    m = len(indeks_layak)
    for i in range(m - 1):
        for j in range(0, m - i - 1):
            if lebih_unggul(indeks_layak[j + 1], indeks_layak[j]):
                indeks_layak[j], indeks_layak[j + 1] = indeks_layak[j + 1], indeks_layak[j]

    for peringkat in range(m):
        idx = indeks_layak[peringkat]
        if peringkat < kuota_beasiswa:
            list_status[idx] = "LOLOS"
        else:
            list_status[idx] = "CADANGAN"
        label_benefit, _ = tentukan_benefit(list_skor[idx], list_status[idx])
        list_benefit[idx] = label_benefit


def atur_kuota():
    global kuota_beasiswa
    print("\n--- ATUR KUOTA PENERIMA BEASISWA ---")
    print(f"Kuota saat ini: {kuota_beasiswa} Mahasiswa")
    while True:
        try:
            kuota_baru = int(input("Masukkan kuota penerima baru (minimal 1): "))
            if kuota_baru >= 1:
                break
            print("[!] Kuota penerima harus minimal 1!")
        except ValueError:
            print("[!] Input tidak valid! Masukkan angka bulat.")

    # Catat peserta LOLOS sebelum perubahan untuk mendeteksi promosi dari CADANGAN
    lolos_sebelum = []
    for i in range(len(list_nim)):
        if list_status[i] == "LOLOS":
            lolos_sebelum.append(list_nim[i])

    kuota_beasiswa = kuota_baru
    perbarui_status_kuota()

    jml_lolos = 0
    jml_cadangan = 0
    promosi = []
    for i in range(len(list_nim)):
        if list_status[i] == "LOLOS":
            jml_lolos += 1
            if list_nim[i] not in lolos_sebelum:
                promosi.append(i)
        elif list_status[i] == "CADANGAN":
            jml_cadangan += 1

    print(f"\n[✓] Kuota berhasil diubah menjadi {kuota_beasiswa} Mahasiswa!")
    print(f"    Status diperbarui -> LOLOS: {jml_lolos} | CADANGAN: {jml_cadangan}")
    for idx in promosi:
        print(
            f"    [↑] Promosi dari CADANGAN -> LOLOS: {list_nama[idx]} ({list_nim[idx]}) "
            f"| Benefit: {list_benefit[idx]}"
        )


def proses_pengunduran_diri():
    perbarui_status_kuota()
    print("\n--- PROSES PENGUNDURAN DIRI / DISKUALIFIKASI PESERTA ---")
    print("Daftar peserta aktif (LOLOS / CADANGAN):")
    ada_aktif = False
    for i in range(len(list_nim)):
        if list_status[i] == "LOLOS" or list_status[i] == "CADANGAN":
            ada_aktif = True
            print(
                f"  - NIM: {list_nim[i]} | Nama: {list_nama[i]} | "
                f"Skor: {list_skor[i]:.1f} | Status: {list_status[i]}"
            )

    if not ada_aktif:
        print("[!] Tidak ada peserta aktif (LOLOS/CADANGAN) yang dapat diproses.")
        return

    while True:
        nim_target = input("Masukkan NIM peserta yang gugur (atau ketik 0 untuk batal): ").strip()
        if nim_target == "0":
            print("Proses dibatalkan.")
            return

        idx_target = -1
        for i in range(len(list_nim)):
            if list_nim[i] == nim_target:
                idx_target = i
                break

        if idx_target == -1:
            print(f"[!] NIM '{nim_target}' tidak ditemukan!")
        elif list_status[idx_target] not in ("LOLOS", "CADANGAN"):
            print(
                f"[!] Peserta {list_nama[idx_target]} berstatus {list_status[idx_target]}. "
                f"Hanya peserta LOLOS atau CADANGAN yang dapat diproses."
            )
        else:
            break

    print("\nPilih Alasan:")
    print("  1. Mengundurkan diri")
    print("  2. Diskualifikasi (data/berkas tidak valid saat verifikasi ulang)")
    while True:
        pilih_alasan = input("Pilihan alasan (1-2): ").strip()
        if pilih_alasan == "1":
            alasan_gugur = "Mengundurkan diri"
            break
        if pilih_alasan == "2":
            alasan_gugur = "Diskualifikasi verifikasi ulang"
            break
        print("[!] Pilihan tidak valid! Masukkan 1 atau 2.")

    # Catat peserta LOLOS sebelum pengunduran diri
    lolos_sebelum = []
    for i in range(len(list_nim)):
        if list_status[i] == "LOLOS":
            lolos_sebelum.append(list_nim[i])

    list_status[idx_target] = "GUGUR"
    list_benefit[idx_target] = "-"
    list_catatan[idx_target] = alasan_gugur

    # Evaluasi ulang kuota agar peringkat teratas di CADANGAN otomatis naik ke LOLOS
    perbarui_status_kuota()

    print(f"\n[✓] Peserta {list_nama[idx_target]} ({list_nim[idx_target]}) ditandai GUGUR ({alasan_gugur}).")
    ada_promosi = False
    for i in range(len(list_nim)):
        if list_status[i] == "LOLOS" and list_nim[i] not in lolos_sebelum:
            ada_promosi = True
            print(
                f"    [↑] Pengganti otomatis dari CADANGAN -> LOLOS: "
                f"{list_nama[i]} ({list_nim[i]}) | Skor: {list_skor[i]:.1f} | Benefit: {list_benefit[i]}"
            )
    if not ada_promosi:
        print("    (Tidak ada peserta cadangan yang naik ke kuota penerima.)")


def laporan_rekapitulasi():
    perbarui_status_kuota()
    total_pendaftar = len(list_nim)
    if total_pendaftar == 0:
        print("\n[!] Belum ada data pendaftar.")
        return

    jumlah_lolos = 0
    jumlah_penuh = 0
    jumlah_parsial = 0
    jumlah_cadangan = 0
    jumlah_tidak_lolos = 0
    jumlah_gugur = 0
    total_dana = 0
    total_ipk = 0.0
    idx_tertinggi = 0

    for i in range(total_pendaftar):
        total_ipk += list_ipk[i]
        if list_status[i] == "LOLOS":
            jumlah_lolos += 1
            _, nominal = tentukan_benefit(list_skor[i], "LOLOS")
            total_dana += nominal
            if nominal == NOMINAL_PENUH:
                jumlah_penuh += 1
            else:
                jumlah_parsial += 1
        elif list_status[i] == "CADANGAN":
            jumlah_cadangan += 1
        elif list_status[i] == "GUGUR":
            jumlah_gugur += 1
        else:
            jumlah_tidak_lolos += 1

        if lebih_unggul(i, idx_tertinggi):
            idx_tertinggi = i

    rata_ipk = round(total_ipk, 4) / total_pendaftar
    persen_lolos = (jumlah_lolos / total_pendaftar) * 100

    # Susun urutan indeks sementara berdasarkan peringkat tanpa mengubah urutan list utama
    indeks_terurut = []
    for i in range(total_pendaftar):
        indeks_terurut.append(i)
    for i in range(total_pendaftar - 1):
        for j in range(0, total_pendaftar - i - 1):
            if lebih_unggul(indeks_terurut[j + 1], indeks_terurut[j]):
                indeks_terurut[j], indeks_terurut[j + 1] = indeks_terurut[j + 1], indeks_terurut[j]

    garis = "=" * 90
    subgaris = "-" * 90
    print("\n" + garis)
    print("                          LAPORAN REKAPITULASI SELEKSI BEASISWA")
    print(garis)

    print("\n[1] RINGKASAN STATISTIK & ANGGARAN")
    print(f"    Kuota Penerima Aktif    : {kuota_beasiswa} Mahasiswa")
    print(f"    Total Pendaftar         : {total_pendaftar} Mahasiswa")
    print(
        f"    - Lolos (Diterima)      : {jumlah_lolos} Mahasiswa ({persen_lolos:.1f}%) "
        f"-> Penuh: {jumlah_penuh} | Parsial: {jumlah_parsial}"
    )
    print(f"    - Cadangan              : {jumlah_cadangan} Mahasiswa")
    print(f"    - Tidak Lolos           : {jumlah_tidak_lolos} Mahasiswa")
    print(f"    - Gugur                 : {jumlah_gugur} Mahasiswa")
    print(f"    Rata-rata IPK           : {rata_ipk:.2f}")
    if list_status[idx_tertinggi] != "GUGUR" and list_skor[idx_tertinggi] > 0:
        print(
            f"    Peringkat 1 Sementara   : {list_nama[idx_tertinggi]} "
            f"(NIM: {list_nim[idx_tertinggi]} | Skor: {list_skor[idx_tertinggi]} | IPK: {list_ipk[idx_tertinggi]:.2f})"
        )
    else:
        print("    Peringkat 1 Sementara   : Belum ada yang lolos")
    print(f"    Total Estimasi Anggaran : Rp{total_dana:,} / semester")

    print("\n[2] KETENTUAN SKEMA BENEFIT BEASISWA")
    print("    - Beasiswa Penuh   (Skor >= 85.0) : Rp6,000,000 / semester (Bantuan UKT 100% + Uang Saku)")
    print("    - Beasiswa Parsial (Skor <  85.0) : Rp3,500,000 / semester (Bantuan UKT 50% + Biaya Buku)")

    # 3. Rincian Penerima Beasiswa (LOLOS)
    print("\n" + subgaris)
    print("[3] DAFTAR PENERIMA BEASISWA (STATUS: LOLOS)")
    print(subgaris)
    peringkat = 1
    ada_lolos = False
    for idx in indeks_terurut:
        if list_status[idx] == "LOLOS":
            ada_lolos = True
            benefit_lengkap = deskripsi_benefit_lengkap(list_skor[idx], "LOLOS")
            print(f"  {peringkat}. {list_nama[idx]} (NIM: {list_nim[idx]}) - Peringkat {peringkat}")
            print(
                f"     Data Diri  : IPK {list_ipk[idx]:.2f} | "
                f"Penghasilan Ortu: Rp{list_penghasilan[idx]:,} | Skor: {list_skor[idx]:.1f}"
            )
            print(f"     Bukti      : {list_bukti[idx]}")
            print(f"     Benefit    : {benefit_lengkap}")
            print(f"     Keterangan : {list_catatan[idx]}")
            peringkat += 1
    if not ada_lolos:
        print("  (Belum ada peserta yang lolos)")

    # 4. Rincian Daftar Cadangan (CADANGAN) beserta penjelasannya
    print("\n" + subgaris)
    print("[4] DAFTAR CADANGAN (STATUS: CADANGAN)")
    print(subgaris)
    no_cad = 1
    ada_cadangan = False
    for idx in indeks_terurut:
        if list_status[idx] == "CADANGAN":
            ada_cadangan = True
            benefit_lengkap = deskripsi_benefit_lengkap(list_skor[idx], "CADANGAN")
            print(f"  {no_cad}. {list_nama[idx]} (NIM: {list_nim[idx]}) - Peringkat {peringkat}")
            print(
                f"     Data Diri  : IPK {list_ipk[idx]:.2f} | "
                f"Penghasilan Ortu: Rp{list_penghasilan[idx]:,} | Skor: {list_skor[idx]:.1f}"
            )
            print(f"     Bukti      : {list_bukti[idx]}")
            print(f"     Benefit    : {benefit_lengkap}")
            print(f"     Keterangan : {list_catatan[idx]} (di luar kuota aktif {kuota_beasiswa})")
            peringkat += 1
            no_cad += 1
    if not ada_cadangan:
        print("  (Tidak ada peserta cadangan saat ini)")
    print("\n  Keterangan Daftar Cadangan:")
    print("  Peserta CADANGAN telah memenuhi seluruh syarat (IPK >= 3.25, Penghasilan < Rp3.000.000,")
    print("  dan Bukti SAH), namun peringkat skornya di luar kuota aktif. Peserta cadangan otomatis")
    print("  naik menjadi LOLOS beserta benefitnya sesuai urutan peringkat jika:")
    print("    a) Kuota penerima ditambah melalui Menu 6 (Atur Kuota), atau")
    print("    b) Ada penerima LOLOS yang mengundurkan diri / didiskualifikasi melalui Menu 7.")

    # 5. Rincian Peserta Tidak Lolos & Gugur beserta Alasannya
    print("\n" + subgaris)
    print("[5] DAFTAR TIDAK LOLOS & GUGUR")
    print(subgaris)
    no_tidak = 1
    ada_tidak = False
    for idx in indeks_terurut:
        if list_status[idx] in ("TIDAK LOLOS", "GUGUR"):
            ada_tidak = True
            label_skor = "Skor Awal" if list_status[idx] == "GUGUR" else "Skor"
            benefit_lengkap = deskripsi_benefit_lengkap(list_skor[idx], list_status[idx])
            print(f"  {no_tidak}. {list_nama[idx]} (NIM: {list_nim[idx]}) - Status: {list_status[idx]}")
            print(
                f"     Data Diri  : IPK {list_ipk[idx]:.2f} | "
                f"Penghasilan Ortu: Rp{list_penghasilan[idx]:,} | {label_skor}: {list_skor[idx]:.1f}"
            )
            print(f"     Bukti      : {list_bukti[idx]}")
            print(f"     Benefit    : {benefit_lengkap}")
            print(f"     Keterangan : {list_catatan[idx]}")
            no_tidak += 1
    if not ada_tidak:
        print("  (Tidak ada peserta yang tidak lolos atau gugur)")
    print(garis)


# ==============================================================================
# MODUL ORANG 3: ALGORITMA LINEAR SEARCH & BUBBLE SORT
# ==============================================================================
def cari_pendaftar():
    perbarui_status_kuota()
    print("\n--- PENCARIAN DATA PENDAFTAR (LINEAR SEARCH) ---")
    while True:
        target = input("Masukkan NIM, Nama, atau Nomor Dokumen yang dicari: ").strip().lower()
        if len(target) >= 2:
            break
        print("[!] Kata kunci pencarian minimal 2 karakter!")

    ditemukan = False

    # Penelusuran berurutan dari indeks 0 sampai akhir list
    for i in range(len(list_nim)):
        if (
            list_nim[i].lower() == target
            or target in list_nama[i].lower()
            or target in list_bukti[i].lower()
        ):
            if not ditemukan:
                print("\n[✓] Data Ditemukan:")
            print(
                f"    - NIM: {list_nim[i]} | Nama: {list_nama[i]} | "
                f"IPK: {list_ipk[i]:.2f} | Penghasilan: Rp{list_penghasilan[i]:,} | "
                f"Bukti: {list_bukti[i]} | Skor: {list_skor[i]:.1f} | "
                f"Status: {list_status[i]} | Benefit: {list_benefit[i]}"
            )
            ditemukan = True

    if not ditemukan:
        print(f"[!] Data dengan kata kunci '{target}' tidak ditemukan.")


def urutkan_peringkat():
    n = len(list_skor)
    # Bubble Sort Descending dengan optimasi early exit (Best Case Theta(n))
    # Urutan: Tier aktif -> Skor tertinggi -> IPK tertinggi -> Penghasilan terendah
    for i in range(n - 1):
        ada_tukar = False
        for j in range(0, n - i - 1):
            if lebih_unggul(j + 1, j):
                # Tukar semua parallel list secara bersamaan agar data tetap sinkron
                list_skor[j], list_skor[j + 1] = list_skor[j + 1], list_skor[j]
                list_nim[j], list_nim[j + 1] = list_nim[j + 1], list_nim[j]
                list_nama[j], list_nama[j + 1] = list_nama[j + 1], list_nama[j]
                list_ipk[j], list_ipk[j + 1] = list_ipk[j + 1], list_ipk[j]
                list_penghasilan[j], list_penghasilan[j + 1] = list_penghasilan[j + 1], list_penghasilan[j]
                list_bukti[j], list_bukti[j + 1] = list_bukti[j + 1], list_bukti[j]
                list_status[j], list_status[j + 1] = list_status[j + 1], list_status[j]
                list_benefit[j], list_benefit[j + 1] = list_benefit[j + 1], list_benefit[j]
                list_catatan[j], list_catatan[j + 1] = list_catatan[j + 1], list_catatan[j]
                ada_tukar = True
        if not ada_tukar:
            break

    perbarui_status_kuota()
    print("\n[✓] Data berhasil diurutkan berdasarkan Peringkat Tertinggi (Bubble Sort)!")
    tampilkan_data()


# ==============================================================================
# PROGRAM UTAMA (MENU INTERAKTIF - ORANG 1)
# ==============================================================================
def main():
    perbarui_status_kuota()
    while True:
        print("\n=== SISTEM SELEKSI PENERIMAAN BEASISWA ===")
        print(f"    (Kuota Penerima Aktif: {kuota_beasiswa} Mahasiswa)")
        print("1. Tampilkan Semua Data Pendaftar")
        print("2. Tambah Data Pendaftar Baru")
        print("3. Cari Pendaftar (Linear Search)")
        print("4. Urutkan Peringkat Skor (Bubble Sort)")
        print("5. Laporan Rekapitulasi Seleksi")
        print("6. Atur Kuota Penerima Beasiswa")
        print("7. Proses Pengunduran Diri / Diskualifikasi")
        print("8. Keluar")

        pilihan = input("Pilih menu (1-8): ").strip()

        if pilihan == "1":
            tampilkan_data()
        elif pilihan == "2":
            tambah_pendaftar()
        elif pilihan == "3":
            cari_pendaftar()
        elif pilihan == "4":
            urutkan_peringkat()
        elif pilihan == "5":
            laporan_rekapitulasi()
        elif pilihan == "6":
            atur_kuota()
        elif pilihan == "7":
            proses_pengunduran_diri()
        elif pilihan == "8":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("[!] Pilihan tidak valid! Silakan masukkan angka 1 sampai 8.")


if __name__ == "__main__":
    main()
