<div align="center">

# LAPORAN PROYEK UJIAN AKHIR SEMESTER
## SISTEM SELEKSI PENERIMAAN BEASISWA

<br>

**Disusun untuk Memenuhi Tugas Ujian Akhir Semester**  
**Mata Kuliah Algoritma Pemrograman**

<br>

---

### IDENTITAS KELOMPOK

| Keterangan | Isi |
| :--- | :--- |
| Nama Kelompok | Sistem Penerimaan Beasiswa |
| Kelas | 1B - Teknik Informatika |
| Mata Kuliah | Algoritma Pemrograman |
| Program Studi | Teknik Informatika |
| Dosen Pengampu | `[Isi Nama Dosen Pengampu]` |
| Tahun Akademik | 2026 / 2027 |

### DAFTAR ANGGOTA KELOMPOK

| No | Bagian Pengerjaan | Nama Lengkap | NIM |
| :-: | :--- | :--- | :--- |
| 1 | Anggota 1 (Tampil Data, Input, Validasi, dan Menu Utama) | Mohamad Rafa Aldiyansyah | 26170042 |
| 2 | Anggota 2 (Logika Seleksi, Kuota, Benefit, dan Rekapitulasi) | Bunga Citra | 26170050 |
| 3 | Anggota 3 (Algoritma *Linear Search* dan *Bubble Sort*) | Muhammad Zahfran Syah | 26170040 |

---

<br>

**PROGRAM STUDI TEKNIK INFORMATIKA**  
**`[ISI NAMA FAKULTAS / UNIVERSITAS]`**  
**2026**

</div>

---

## DAFTAR ISI

| Bagian | Halaman |
| :--- | ---: |
| HALAMAN JUDUL | i |
| DAFTAR ISI | ii |
| BAB I PENDAHULUAN | 1 |
| 1.1 Latar Belakang | 1 |
| 1.2 Rumusan Masalah | 1 |
| 1.3 Tujuan | 2 |
| BAB II ANALISIS KEBUTUHAN SISTEM | 3 |
| 2.1 Kriteria Seleksi, Verifikasi Bukti, Kuota, dan Benefit | 3 |
| 2.2 Kebutuhan Fungsional Program | 4 |
| 2.3 Kebutuhan Perangkat Lunak dan Batasan Implementasi | 5 |
| BAB III PERANCANGAN ALGORITMA DAN PSEUDOCODE | 6 |
| 3.1 Alur Kerja Sistem | 6 |
| 3.2 Perancangan Struktur Data (*Parallel List*) | 6 |
| 3.3 *Pseudocode* Program | 7 |
| BAB IV IMPLEMENTASI PROGRAM DAN PENJELASAN KODE | 10 |
| 4.1 Cara Menjalankan Program | 10 |
| 4.2 Penjelasan Fungsi Modul Anggota 1 | 10 |
| 4.3 Penjelasan Fungsi Modul Anggota 2 | 11 |
| 4.4 Penjelasan Fungsi Modul Anggota 3 | 12 |
| BAB V PENGUJIAN PROGRAM BESERTA BUKTI OUTPUT | 13 |
| 5.1 Pengujian Fungsional Menu 1 sampai 8 | 13 |
| 5.2 Pengujian Validasi Input Error | 14 |
| 5.3 Bukti Output Terminal Pengujian Menu 1 sampai 8 | 15 |
| 5.4 Bukti Output Terminal Pengujian Validasi Input Error | 18 |
| BAB VI ANALISIS PERCABANGAN DAN PERULANGAN | 20 |
| 6.1 Penggunaan Percabangan | 20 |
| 6.2 Penggunaan Operator Aritmatika, Perbandingan, dan Logika | 20 |
| 6.3 Penggunaan Perulangan dan Optimasi *Early Exit* | 21 |
| 6.4 Penanganan Eksepsi (`try-except ValueError`) | 21 |
| BAB VII KESIMPULAN DAN SARAN | 23 |
| 7.1 Kesimpulan | 23 |
| 7.2 Saran | 23 |
| DAFTAR PUSTAKA | 24 |
| LAMPIRAN | 25 |

---

## BAB I PENDAHULUAN

### 1.1 Latar Belakang
Pelaksanaan seleksi penerima beasiswa di lingkungan perguruan tinggi mengharuskan panitia memeriksa banyak data mahasiswa sekaligus, mulai dari Nomor Induk Mahasiswa (NIM), nama lengkap, Indeks Prestasi Kumulatif (IPK), penghasilan orang tua, hingga keabsahan dokumen bukti penghasilan. Ketika pemeriksaan berkas, perhitungan skor, pengaturan kuota, dan penentuan besaran bantuan masih dilakukan secara manual, potensi munculnya kekeliruan tergolong tinggi. Kesalahan yang kerap terjadi antara lain pencatatan NIM ganda, penggunaan satu berkas penghasilan oleh lebih dari satu peserta, kesalahan urutan peringkat, sampai kebingungan menentukan pengganti saat ada penerima yang mengundurkan diri.

Penggunaan aplikasi konsol sederhana dapat membantu panitia menerapkan aturan seleksi secara konsisten. Setiap data yang dimasukkan terlebih dahulu melewati pemeriksaan format dan rentang nilai sebelum dicatat. Selain memeriksa nilai IPK dan penghasilan, program juga meminta jenis dokumen bukti penghasilan, nomor surat unik, dan hasil verifikasi panitia. Apabila pendaftar dinyatakan layak, sistem menghitung skor, membandingkannya terhadap kuota penerima yang tersedia, menentukan kategori benefit beasiswa, serta menempatkan peserta yang melampaui kuota ke dalam daftar cadangan.

Pada proyek Ujian Akhir Semester (UAS) mata kuliah Algoritma Pemrograman ini, kelompok kami membangun aplikasi Sistem Seleksi Penerimaan Beasiswa menggunakan bahasa Python 3 murni tanpa pernyataan `import` maupun pustaka pihak ketiga. Batasan Python murni ini melatih penguasaan materi dasar pemrograman secara langsung, mencakup pengelolaan *parallel list*, validasi masukan, percabangan, perulangan, penanganan eksepsi, algoritma *linear search*, serta *bubble sort* dengan penghentian dini (*early exit*).

### 1.2 Rumusan Masalah
Berdasarkan uraian latar belakang di atas, permasalahan yang diselesaikan dalam proyek ini dirumuskan sebagai berikut:
1. Bagaimana menyimpan atribut pendaftar beasiswa menggunakan sembilan *parallel list* sehingga seluruh data mahasiswa tetap sinkron ketika dilakukan penambahan data, pengurutan peringkat, perubahan kuota, maupun pengunduran diri?
2. Bagaimana menerapkan tiga syarat kelayakan (`IPK >= 3.25`, `Penghasilan Orang Tua < Rp 3.000.000`, dan bukti penghasilan berstatus `[SAH]`), perhitungan skor, pembagian skema benefit beasiswa, serta mekanisme daftar cadangan dalam Python murni?
3. Bagaimana merancang validasi masukan dan penanganan eksepsi agar program tetap stabil ketika pengguna memasukkan NIM ganda atau non-angka, nama berisi angka, IPK di luar rentang, penghasilan negatif, nomor dokumen duplikat, atau kata kunci pencarian kurang dari 2 karakter?
4. Bagaimana mengimplementasikan algoritma *linear search* untuk pencarian NIM, nama, maupun nomor dokumen serta *bubble sort* menurun dengan *tie-breaker* dan optimasi *early exit* tanpa memakai fungsi *sorting* bawaan?

### 1.3 Tujuan
Penyusunan proyek dan laporan akhir ini bertujuan untuk:
1. Menghasilkan program konsol Sistem Seleksi Penerimaan Beasiswa pada berkas `main.py` dengan bahasa Python 3 murni tanpa pernyataan `import`.
2. Membagi pengembangan kode ke dalam tiga modul fungsi yang jelas sesuai peran masing-masing anggota kelompok.
3. Menyediakan delapan menu fungsional lengkap, meliputi tampil data, tambah data tervalidasi beserta verifikasi bukti, pencarian *linear search*, pengurutan *bubble sort*, laporan rekapitulasi terstruktur, pengaturan kuota, proses pengunduran diri atau diskualifikasi, dan menu keluar.
4. Membuktikan keandalan seluruh fitur dan validasi program melalui pengujian fungsional maupun pengujian kasus kesalahan input di terminal.

---

## BAB II ANALISIS KEBUTUHAN SISTEM

### 2.1 Kriteria Seleksi, Verifikasi Bukti, Kuota, dan Benefit
Penentuan kelayakan pendaftar pada sistem ini mensyaratkan terpenuhinya tiga kondisi secara bersamaan melalui operasi logika `AND`. Pertama, nilai `IPK >= 3.25` dalam rentang valid `0.00` sampai `4.00`. Kedua, `Penghasilan Orang Tua < Rp 3.000.000` berupa bilangan bulat tidak negatif. Ketiga, pendaftar melampirkan bukti penghasilan (Slip Gaji, SKTM, atau Surat Keterangan RT/RW) dengan nomor dokumen unik yang telah dinyatakan **`[SAH]`** pada tahap verifikasi panitia. Apabila salah satu syarat tidak terpenuhi—misalnya bukti tidak dilampirkan (`Tidak Ada`) atau ditolak panitia (`[DITOLAK]`)—peserta langsung berstatus `TIDAK LOLOS` dengan skor `0.0` disertai catatan alasan spesifik.

Pencatatan nomor dokumen (contohnya `SG-001`, `SKTM-002`, atau `SKP-005`) memiliki tiga fungsi teknis di dalam program, yaitu sebagai jejak audit terhadap berkas fisik atau PDF milik panitia, mencegah pemakaian satu dokumen yang sama oleh dua pendaftar berbeda melalui pemeriksaan anti-duplikasi, serta menjadi kunci pelacakan cepat pada fitur pencarian di Menu 3.

Bagi pendaftar yang memenuhi seluruh syarat kelayakan, sistem menghitung skor pemeringkatan menggunakan rumus berikut:

$$\text{Skor} = \text{round}\left((\text{IPK} \times 20) + \frac{3.000.000 - \text{Penghasilan}}{100.000},\ 1\right)$$

Komponen akademik (`IPK * 20`) memberi bobot hingga `80.0` poin untuk IPK `4.00`, sedangkan komponen ekonomi (`(3.000.000 - Penghasilan) / 100.000`) menambah bobot lebih besar bagi keluarga dengan penghasilan lebih rendah. Selanjutnya, penentuan penerima dibatasi oleh variabel **`kuota_beasiswa`** (nilai awal `3` mahasiswa dan dapat diubah melalui Menu 6). Peserta layak pada peringkat `1` sampai batas kuota memperoleh status **`LOLOS`**, sedangkan peserta layak di luar kuota ditempatkan pada status **`CADANGAN`**. Peserta cadangan akan naik secara otomatis menjadi `LOLOS` sesuai urutan peringkat jika kuota ditambah di Menu 6 atau terdapat penerima yang mengundurkan diri maupun didiskualifikasi melalui Menu 7 (`GUGUR`).

Setiap penerima berstatus `LOLOS` memperoleh skema **benefit beasiswa berjenjang** per semester sesuai skornya:
1. **Beasiswa Penuh (`Skor >= 85.0`):** senilai `Rp6.000.000` per semester berupa bantuan UKT 100% ditambah uang saku.
2. **Beasiswa Parsial (`Skor < 85.0`):** senilai `Rp3.500.000` per semester berupa bantuan UKT 50% ditambah biaya buku.
3. Peserta berstatus `CADANGAN` menampilkan keterangan `Menunggu Kuota`, sedangkan peserta `TIDAK LOLOS` dan `GUGUR` tidak menerima benefit (`-`).

### 2.2 Kebutuhan Fungsional Program
Antarmuka program berjalan pada terminal dengan delapan pilihan menu utama yang dapat diakses berulang selama sesi berlangsung. Ringkasan seluruh menu ditampilkan pada Tabel 2.1.

**Tabel 2.1** Daftar Kebutuhan Fungsional Menu Program

| No | Nama Menu | Penjelasan Fungsional |
| :-: | :--- | :--- |
| 1 | Tampilkan Semua Data Pendaftar | Menampilkan seluruh data mahasiswa dalam tabel rapi berisi kolom No, NIM, Nama Mahasiswa, IPK, Penghasilan, Bukti Penghasilan, Skor, Status, dan Benefit per semester beserta ringkasan kuota. |
| 2 | Tambah Data Pendaftar Baru | Menerima masukan NIM, nama lengkap, IPK, penghasilan orang tua, jenis dan nomor bukti penghasilan, serta hasil verifikasi panitia (`y/n`), lalu menghitung skor, mengevaluasi kuota, dan menyimpan data ke seluruh daftar. |
| 3 | Cari Pendaftar (*Linear Search*) | Menelusuri daftar secara beruntun berdasarkan NIM, potongan nama, atau nomor dokumen dengan syarat kata kunci minimal 2 karakter. |
| 4 | Urutkan Peringkat Skor (*Bubble Sort*) | Mengurutkan seluruh sembilan *parallel list* secara menurun dengan prioritas tier aktif, skor tertinggi, IPK tertinggi, dan penghasilan terendah menggunakan *bubble sort* beroptimasi *early exit*. |
| 5 | Laporan Rekapitulasi Seleksi | Menyajikan laporan lima bagian meliputi ringkasan statistik dan estimasi anggaran, ketentuan skema benefit, daftar penerima `LOLOS`, daftar `CADANGAN` beserta penjelasannya, serta daftar `TIDAK LOLOS` dan `GUGUR` beserta alasannya. |
| 6 | Atur Kuota Penerima Beasiswa | Mengubah jumlah kuota penerima aktif (`>= 1`) dan langsung mengevaluasi ulang status serta menampilkan daftar peserta cadangan yang naik menjadi `LOLOS`. |
| 7 | Proses Pengunduran Diri / Diskualifikasi | Menandai peserta aktif (`LOLOS` atau `CADANGAN`) menjadi `GUGUR` beserta alasannya, lalu secara otomatis menaikkan peringkat teratas di daftar `CADANGAN` menjadi `LOLOS`. |
| 8 | Keluar | Menghentikan perulangan menu utama dan mengakhiri eksekusi program secara bersih. |

### 2.3 Kebutuhan Perangkat Lunak dan Batasan Implementasi
Program dibangun agar langsung dapat dijalankan pada perangkat praktikum tanpa pemasangan modul tambahan. Perangkat lunak yang diperlukan hanyalah penerjemah **Python 3** (disarankan versi 3.8 ke atas guna mendukung pemformatan *f-string*) dan aplikasi terminal standar seperti PowerShell, Command Prompt, atau terminal Visual Studio Code.

Mengikuti ketentuan tugas UAS, berkas `main.py` ditulis murni tanpa pernyataan `import`. Seluruh proses validasi, perhitungan, pencarian, dan pengurutan hanya memanfaatkan fungsi bawaan Python (`print`, `input`, `len`, `range`, `float`, `int`, `round`) dan metode dasar tipe *list* serta *string*. Saat program mulai dijalankan, lima data awal mahasiswa telah tersedia secara langsung di dalam kode (*hardcoded*) sehingga seluruh delapan menu bisa segera diuji.

---

## BAB III PERANCANGAN ALGORITMA DAN PSEUDOCODE

### 3.1 Alur Kerja Sistem
Saat `main.py` dijalankan, sembilan *parallel list* global beserta variabel `kuota_beasiswa = 3` langsung diinisialisasi. Fungsi `main()` terlebih dahulu memanggil `perbarui_status_kuota()` untuk memastikan konsistensi status dan benefit data awal, lalu masuk ke siklus `while True` yang menampilkan delapan pilihan menu. Setiap pilihan `1` sampai `7` mengeksekusi fungsi terkait dan kembali ke menu utama, sedangkan pilihan `8` menghentikan perulangan dengan `break`. Alur lengkap kerja program digambarkan pada Gambar 3.1.

```mermaid
flowchart TD
    A(["Mulai Program"]) --> B["Inisialisasi 9 Parallel List (5 Data Awal) & Kuota = 3"]
    B --> C["Tampilkan Menu Utama (1-8)"]
    C --> D["Input Pilihan Menu"]
    D --> E{{"Pilihan?"}}
    E -- "1" --> F["tampilkan_data()"]
    E -- "2" --> G["tambah_pendaftar() -> hitung_seleksi() -> perbarui_status_kuota()"]
    E -- "3" --> H["cari_pendaftar() (Linear Search >= 2 kar)"]
    E -- "4" --> I["urutkan_peringkat() (Bubble Sort Early Exit)"]
    E -- "5" --> J["laporan_rekapitulasi()"]
    E -- "6" --> K["atur_kuota() -> perbarui_status_kuota()"]
    E -- "7" --> L["proses_pengunduran_diri() -> promosi CADANGAN"]
    E -- "8" --> M["Selesai"]
```

### 3.2 Perancangan Struktur Data (*Parallel List*)
Seluruh data pendaftar dikelola melalui sembilan *parallel list* di mana indeks ke-`i` pada setiap daftar menyimpan atribut milik mahasiswa yang sama. Rincian kesembilan variabel tersebut disajikan pada Tabel 3.1, sedangkan lima data awal yang tertanam di dalam program tercantum pada Tabel 3.2.

**Tabel 3.1** Rincian Sembilan Variabel *Parallel List*

| Nama Variabel | Tipe Elemen | Keterangan | Contoh Indeks `0` |
| :--- | :--- | :--- | :--- |
| `list_nim` | `str` | NIM unik pendaftar (`4–15` digit angka) | `"260101"` |
| `list_nama` | `str` | Nama lengkap mahasiswa | `"Andi Pratama"` |
| `list_ipk` | `float` | Nilai IPK dalam rentang `0.00–4.00` | `3.65` |
| `list_penghasilan` | `int` | Penghasilan orang tua per bulan (Rupiah) | `2500000` |
| `list_bukti` | `str` | Jenis bukti, nomor dokumen, dan status verifikasi | `"Slip Gaji (SG-001) [SAH]"` |
| `list_skor` | `float` | Skor pemeringkatan hasil seleksi | `78.0` |
| `list_status` | `str` | Status akhir (`LOLOS`, `CADANGAN`, `TIDAK LOLOS`, `GUGUR`) | `"LOLOS"` |
| `list_benefit` | `str` | Ringkasan benefit per semester | `"Parsial (Rp3.500.000)"` |
| `list_catatan` | `str` | Keterangan kelulusan atau alasan tidak lolos/gugur | `"Memenuhi seluruh syarat"` |

**Tabel 3.2** Lima Data Awal Pendaftar Beasiswa (`kuota_beasiswa = 3`)

| No | NIM | Nama Mahasiswa | IPK | Penghasilan | Bukti Penghasilan | Skor | Status |
| :-: | :--- | :--- | :-: | :-: | :--- | :-: | :--- |
| 1 | `260101` | Andi Pratama | `3.65` | Rp2.500.000 | Slip Gaji (`SG-001`) `[SAH]` | `78.0` | LOLOS |
| 2 | `260102` | Siti Aminah | `3.80` | Rp1.800.000 | SKTM (`SKTM-002`) `[SAH]` | `88.0` | LOLOS |
| 3 | `260103` | Budi Santoso | `3.10` | Rp2.200.000 | Slip Gaji (`SG-003`) `[SAH]` | `0.0` | TIDAK LOLOS |
| 4 | `260104` | Dewi Lestari | `3.45` | Rp4.500.000 | Slip Gaji (`SG-004`) `[SAH]` | `0.0` | TIDAK LOLOS |
| 5 | `260105` | Rizky Ramadhan | `3.90` | Rp2.900.000 | RT/RW (`SKP-005`) `[SAH]` | `79.0` | LOLOS |

### 3.3 *Pseudocode* Program
Rancangan logika seluruh modul fungsi dituangkan dalam *pseudocode* berikut sebelum diimplementasikan ke Python.

```text
PROGRAM Sistem_Seleksi_Beasiswa

DEKLARASI GLOBAL:
    Inisialisasi 9 parallel list (list_nim, list_nama, list_ipk, list_penghasilan,
    list_bukti, list_skor, list_status, list_benefit, list_catatan) dengan 5 data awal
    kuota_beasiswa  <- 3
    NOMINAL_PENUH   <- 6000000
    NOMINAL_PARSIAL <- 3500000

FUNGSI tingkat_prioritas(idx) -> int
    JIKA list_status[idx] == "GUGUR" MAKA KEMBALIKAN 0
    JIKA list_skor[idx] > 0 MAKA KEMBALIKAN 2
    KEMBALIKAN 1
AKHIR FUNGSI

FUNGSI lebih_unggul(idx_a, idx_b) -> bool
    JIKA tingkat_prioritas(idx_a) != tingkat_prioritas(idx_b) MAKA
        KEMBALIKAN tingkat_prioritas(idx_a) > tingkat_prioritas(idx_b)
    JIKA list_skor[idx_a] != list_skor[idx_b] MAKA
        KEMBALIKAN list_skor[idx_a] > list_skor[idx_b]
    JIKA list_ipk[idx_a] != list_ipk[idx_b] MAKA
        KEMBALIKAN list_ipk[idx_a] > list_ipk[idx_b]
    KEMBALIKAN list_penghasilan[idx_a] < list_penghasilan[idx_b]
AKHIR FUNGSI

FUNGSI tentukan_benefit(skor, status) -> (label, nominal)
    JIKA status == "LOLOS" MAKA
        JIKA skor >= 85.0 MAKA KEMBALIKAN ("Penuh (Rp6.000.000)", 6000000)
        KEMBALIKAN ("Parsial (Rp3.500.000)", 3500000)
    JIKA status == "CADANGAN" MAKA KEMBALIKAN ("Menunggu Kuota", 0)
    KEMBALIKAN ("-", 0)
AKHIR FUNGSI

FUNGSI hitung_seleksi(ipk, penghasilan, bukti) -> (skor, status, alasan)
    bukti_sah <- bukti diakhiri "[SAH]"
    JIKA ipk >= 3.25 DAN penghasilan < 3000000 DAN bukti_sah MAKA
        status <- "LOLOS"
        skor   <- ROUND((ipk * 20) + ((3000000 - penghasilan) / 100000), 1)
        alasan <- "Memenuhi seluruh syarat"
    SELAIN ITU
        status <- "TIDAK LOLOS"
        skor   <- 0.0
        alasan <- gabungkan penyebab (IPK < 3.25 / Penghasilan >= 3jt / Tanpa bukti / Ditolak)
    AKHIR JIKA
    KEMBALIKAN skor, status, alasan
AKHIR FUNGSI

PROSEDUR perbarui_status_kuota()
    Kumpulkan seluruh indeks aktif (bukan GUGUR dan skor > 0) ke indeks_layak
    Urutkan indeks_layak secara menurun menggunakan fungsi lebih_unggul()
    UNTUK peringkat <- 0 SAMPAI panjang(indeks_layak) - 1 LAKUKAN
        idx <- indeks_layak[peringkat]
        JIKA peringkat < kuota_beasiswa MAKA list_status[idx] <- "LOLOS"
        SELAIN ITU list_status[idx] <- "CADANGAN"
        list_benefit[idx], _ <- tentukan_benefit(list_skor[idx], list_status[idx])
    AKHIR UNTUK
AKHIR PROSEDUR

FUNGSI input_bukti_penghasilan() -> str
    TAMPILKAN pilihan 1. Slip Gaji, 2. SKTM, 3. Surat Ket. RT/RW, 4. Tidak Ada
    ULANGI hingga pilihan valid (1-4)
        JIKA pilihan == "4" MAKA KEMBALIKAN "Tidak Ada"
    AKHIR ULANGI
    ULANGI hingga kode dokumen 4-15 karakter, mengandung angka, format sah, & belum ada
        INPUT kode
    AKHIR ULANGI
    ULANGI hingga input verifikasi panitia 'y' atau 'n'
        JIKA 'y' MAKA KEMBALIKAN "<jenis> (<kode>) [SAH]"
        JIKA 'n' MAKA KEMBALIKAN "<jenis> (<kode>) [DITOLAK]"
    AKHIR ULANGI
AKHIR FUNGSI

PROSEDUR tambah_pendaftar()
    Validasi NIM (angka 4-15 digit, tidak duplikat)
    Validasi Nama (tidak kosong, hanya huruf/spasi/tanda baca nama)
    Validasi IPK (try-except float, 0.00 - 4.00)
    Validasi Penghasilan (try-except int, >= 0)
    bukti <- input_bukti_penghasilan()
    skor, status_awal, alasan <- hitung_seleksi(ipk, penghasilan, bukti)
    Simpan seluruh atribut ke 9 parallel list (.append)
    PANGGIL perbarui_status_kuota()
    CETAK konfirmasi hasil seleksi, bukti, status akhir, dan benefit
AKHIR PROSEDUR

PROSEDUR atur_kuota()
    Validasi kuota_baru (try-except int, >= 1)
    Catat peserta LOLOS sebelum perubahan
    kuota_beasiswa <- kuota_baru
    PANGGIL perbarui_status_kuota()
    CETAK ringkasan status terbaru serta peserta CADANGAN yang promosi ke LOLOS
AKHIR PROSEDUR

PROSEDUR proses_pengunduran_diri()
    Tampilkan peserta aktif (LOLOS / CADANGAN)
    Validasi NIM target (harus ditemukan dan berstatus LOLOS/CADANGAN, atau 0 untuk batal)
    Pilih alasan (1. Mengundurkan diri / 2. Diskualifikasi verifikasi ulang)
    Ubah list_status[idx_target] <- "GUGUR", list_benefit <- "-", list_catatan <- alasan
    PANGGIL perbarui_status_kuota()
    CETAK konfirmasi gugur dan peserta CADANGAN yang otomatis naik menjadi LOLOS
AKHIR PROSEDUR

PROSEDUR laporan_rekapitulasi()
    PANGGIL perbarui_status_kuota()
    Hitung statistik (total, lolos penuh/parsial, cadangan, tidak lolos, gugur, rata IPK, total dana)
    Susun indeks_terurut sementara menggunakan lebih_unggul()
    CETAK [1] Ringkasan Statistik & Anggaran, [2] Ketentuan Benefit,
          [3] Daftar LOLOS, [4] Daftar CADANGAN + penjelasannya, [5] Daftar TIDAK LOLOS & GUGUR
AKHIR PROSEDUR

PROSEDUR cari_pendaftar()
    ULANGI SELAMA TRUE
        INPUT target (strip & lowercase)
        JIKA panjang(target) >= 2 MAKA KELUAR PERULANGAN
        CETAK "[!] Kata kunci pencarian minimal 2 karakter!"
    AKHIR ULANGI
    Telusuri indeks 0 sampai akhir: cocokkan NIM persis, potongan Nama, atau potongan Bukti
    CETAK hasil yang cocok atau pesan tidak ditemukan
AKHIR PROSEDUR

PROSEDUR urutkan_peringkat()
    n <- panjang(list_skor)
    UNTUK i <- 0 SAMPAI n - 2 LAKUKAN
        ada_tukar <- FALSE
        UNTUK j <- 0 SAMPAI n - i - 2 LAKUKAN
            JIKA lebih_unggul(j + 1, j) MAKA
                TUKAR posisi [j] dan [j + 1] pada kesembilan parallel list
                ada_tukar <- TRUE
            AKHIR JIKA
        AKHIR UNTUK
        JIKA TIDAK ada_tukar MAKA KELUAR PERULANGAN   // Early exit: Best Case Theta(n)
    AKHIR UNTUK
    PANGGIL perbarui_status_kuota() dan tampilkan_data()
AKHIR PROSEDUR

PROSEDUR main()
    PANGGIL perbarui_status_kuota()
    ULANGI SELAMA TRUE
        CETAK Menu 1 sampai 8
        INPUT pilihan
        Jalankan prosedur sesuai pilihan 1..7; jika 8 maka cetak penutup dan BREAK
    AKHIR ULANGI
AKHIR PROSEDUR
```

---

## BAB IV IMPLEMENTASI PROGRAM DAN PENJELASAN KODE

### 4.1 Cara Menjalankan Program
Seluruh implementasi tersimpan dalam satu berkas utama bernama `main.py`. Langkah menjalankannya adalah sebagai berikut:
1. Pastikan penerjemah Python 3 telah terpasang pada perangkat.
2. Buka terminal (PowerShell, Command Prompt, atau terminal Visual Studio Code), lalu arahkan ke direktori proyek `sistem-seleksi-beasiswa1bti`.
3. Jalankan perintah berikut:
   ```bash
   python main.py
   ```
4. Pilih angka menu `1` sampai `8` sesuai kebutuhan dan tekan tombol **Enter**.

### 4.2 Penjelasan Fungsi Modul Anggota 1
Mohamad Rafa Aldiyansyah (Anggota 1) mengerjakan seluruh bagian interaksi pengguna, validasi input, serta alur menu utama.

Fungsi `potong_teks(teks, maks)` dan `tampilkan_data()` (baris 49–91) bertugas menampilkan seluruh data dalam tabel berlebar 130 karakter agar kolom NIM, Nama, IPK, Penghasilan, Bukti, Skor, Status, dan Benefit tetap sejajar walaupun ada teks yang panjang. Sebelum mencetak, `tampilkan_data()` memanggil `perbarui_status_kuota()` dan menampilkan rekap jumlah tiap status di bagian bawah tabel.

Validasi bukti penghasilan ditangani oleh `kode_bukti_sudah_ada(kode)` dan `input_bukti_penghasilan()` (baris 94–157). Pengguna memilih jenis bukti (`1–4`), memasukkan nomor dokumen berukuran `4–15` karakter yang wajib mengandung angka dan belum dipakai pendaftar lain, kemudian memasukkan hasil verifikasi panitia (`y` untuk `[SAH]` atau `n` untuk `[DITOLAK]`).

Fungsi `tambah_pendaftar()` (baris 160–241) memvalidasi NIM (hanya digit angka `4–15` karakter dan unik), nama lengkap (hanya huruf serta tanda baca nama wajar), IPK (`0.00–4.00` dalam blok `try-except ValueError`), dan penghasilan orang tua (`>= 0` dalam `try-except ValueError`). Setelah `hitung_seleksi()` mengembalikan skor dan alasan, data ditambahkan ke kesembilan *parallel list* dan `perbarui_status_kuota()` langsung dijalankan untuk menyesuaikan status seluruh peserta. Sementara itu, `main()` (baris 689–727) mengendalikan perulangan menu utama `1–8`.

### 4.3 Penjelasan Fungsi Modul Anggota 2
Bunga Citra (Anggota 2) menangani logika seleksi, penentuan peringkat berjenjang, kuota, benefit, pengunduran diri, serta penyusunan laporan rekapitulasi.

Fungsi `tingkat_prioritas(idx)` dan `lebih_unggul(idx_a, idx_b)` (baris 247–268) menyediakan aturan pembandingan tunggal yang dipakai seragam oleh seluruh proses pemeringkatan. Pendaftar aktif yang memenuhi syarat selalu berada di tier teratas (`2`), diikuti peserta `TIDAK LOLOS` (`1`), dan peserta `GUGUR` di tier terbawah (`0`). Bila skor seri, penentuan pemenang menggunakan *tie-breaker* berupa IPK yang lebih tinggi, lalu penghasilan orang tua yang lebih rendah.

Fungsi `tentukan_benefit(skor, status)` dan `deskripsi_benefit_lengkap(skor, status)` (baris 271–293) memetakan status dan skor ke kategori `Beasiswa Penuh` (`Rp6.000.000/smt`) atau `Beasiswa Parsial` (`Rp3.500.000/smt`). Adapun `hitung_seleksi(ipk, penghasilan, bukti)` (baris 296–317) menguji ketiga syarat kelulusan sekaligus mencatat penyebab kegagalan secara rinci.

Pengelolaan kuota dijalankan oleh `perbarui_status_kuota()` dan `atur_kuota()` (baris 320–388). Fungsi `perbarui_status_kuota()` mengurutkan indeks peserta layak secara sementara tanpa merusak urutan tabel asli, lalu memberi status `LOLOS` bagi peringkat di bawah `kuota_beasiswa` dan `CADANGAN` bagi selebihnya. Apabila ada penerima yang mundur atau gagal verifikasi ulang, `proses_pengunduran_diri()` (baris 391–466) menandai peserta tersebut sebagai `GUGUR`, memanggil ulang `perbarui_status_kuota()`, dan langsung menampilkan peserta cadangan yang naik menjadi `LOLOS`. Terakhir, `laporan_rekapitulasi()` (baris 469–621) menyusun laporan lima bagian berlebar 90 karakter sehingga mudah dibaca di terminal standar dan memperlihatkan total estimasi anggaran, ketentuan benefit, serta rincian lengkap tiap peserta.

### 4.4 Penjelasan Fungsi Modul Anggota 3
Muhammad Zahfran Syah (Anggota 3) mengimplementasikan algoritma pencarian dan pengurutan secara mandiri tanpa memakai metode *sorting* bawaan Python.

Fungsi `cari_pendaftar()` (baris 627–656) menerapkan *linear search* dari indeks `0` hingga elemen terakhir. Sebelum pencarian berjalan, input dinormalisasi dengan `.strip().lower()` dan divalidasi agar memiliki panjang minimal 2 karakter (`len(target) >= 2`) sehingga pencarian satu huruf tidak menampilkan terlalu banyak data sekaligus. Pencocokan dilakukan terhadap NIM secara tepat, potongan nama mahasiswa, maupun potongan nomor/jenis dokumen pada `list_bukti`.

Fungsi `urutkan_peringkat()` (baris 659–684) menerapkan *bubble sort* menurun dengan memanfaatkan pembanding `lebih_unggul(j + 1, j)`. Setiap kali elemen berikutnya lebih unggul, pertukaran posisi dilakukan serempak pada seluruh sembilan *parallel list* agar data setiap mahasiswa tetap utuh. Fungsi ini juga dilengkapi variabel penanda `ada_tukar = False` di setiap awal lintasan luar; apabila tidak terjadi satu pun pertukaran selama satu putaran penuh, perulangan langsung dihentikan memakai `break` (*early exit*) sehingga kompleksitas kasus terbaiknya menjadi $\Theta(n)$.

---

## BAB V PENGUJIAN PROGRAM BESERTA BUKTI OUTPUT

Pengujian program dilakukan memakai metode *black-box testing* dengan menjalankan `main.py` langsung melalui terminal Python 3. Pengujian dibagi menjadi dua rangkaian: pengujian seluruh fitur fungsional Menu 1 sampai 8 serta pengujian ketahanan validasi terhadap berbagai skenario input salah.

### 5.1 Pengujian Fungsional Menu 1 sampai 8
Rangkaian pertama menguji jalannya kedelapan menu dalam satu sesi berurutan, mencakup data awal, penambahan pendaftar sah dan bukti ditolak, pencarian, pengurutan, laporan rekapitulasi, perubahan kuota, dan pengunduran diri penerima. Hasil pengamatannya dirangkum pada Tabel 5.1.

**Tabel 5.1** Hasil Pengujian Fungsional Menu 1 sampai 8

| No | Skenario Pengujian | Masukan Uji | Hasil yang Diharapkan | Hasil Pengamatan | Status |
| :-: | :--- | :--- | :--- | :--- | :-: |
| 1 | Menu 1: Tampil data awal | `1` | Tabel 5 data awal tampil lengkap (`3 LOLOS`, `2 TIDAK LOLOS`) | Seluruh 5 data awal tampil sejajar beserta bukti dan benefit | **Berhasil** |
| 2a | Menu 2: Tambah pendaftar bukti `[SAH]` | `2`, `260106`, `Fajar Nugroho`, `3.75`, `2000000`, bukti `1`, `SG-006`, verif `y` | Skor `85.0`, `LOLOS`, `Penuh (Rp6.000.000)`; Andi turun jadi `CADANGAN` | Notifikasi berhasil tampil dengan Skor `85.0`, Status `LOLOS`, dan Benefit Penuh | **Berhasil** |
| 2b | Menu 2: Tambah pendaftar bukti `[DITOLAK]` | `2`, `260107`, `Rina Melati`, `3.90`, `1500000`, bukti `2`, `SKTM-007`, verif `n` | Skor `0.0`, `TIDAK LOLOS (Bukti penghasilan ditolak panitia)` | Ditolak otomatis dengan alasan bukti ditolak panitia meski IPK `3.90` | **Berhasil** |
| 3 | Menu 3: Pencarian *linear search* | `3`, kata kunci `Siti` | Menemukan Siti Aminah (`260102`) lengkap dengan bukti & benefit | Data `260102 \| Siti Aminah \| Skor: 88.0 \| Penuh (Rp6.000.000)` tampil | **Berhasil** |
| 4 | Menu 4: Pengurutan *bubble sort* | `4` | Seluruh 7 data terurut menurun dan 9 *list* tetap sinkron | Urutan sesuai peringkat dari Siti (`88.0`) hingga Budi (`0.0`) tanpa data tertukar | **Berhasil** |
| 5 | Menu 5: Laporan rekapitulasi | `5` | 5 blok laporan tampil lengkap; total anggaran `Rp15,500,000/smt` | Statistik, skema benefit, daftar LOLOS, CADANGAN, dan TIDAK LOLOS akurat | **Berhasil** |
| 6 | Menu 6: Ubah kuota menjadi `2` | `6`, `2` | Status diperbarui menjadi `2 LOLOS` dan `2 CADANGAN` | Kuota berubah menjadi 2; Rizky bergeser ke `CADANGAN` | **Berhasil** |
| 7 | Menu 7: Pengunduran diri Siti (`260102`) | `7`, `260102`, alasan `1` | Siti menjadi `GUGUR`; Rizky promosi otomatis `CADANGAN -> LOLOS` | Promosi otomatis `Rizky Ramadhan (260105)` dengan Benefit Parsial berhasil | **Berhasil** |
| 8 | Menu 8: Keluar program | `8` | Pesan penutup tampil dan program selesai dengan exit code `0` | `Terima kasih. Program selesai.` | **Berhasil** |

### 5.2 Pengujian Validasi Input Error
Rangkaian kedua menguji ketangguhan validasi program saat menerima pilihan menu salah, NIM duplikat dan non-angka, nama berisi angka, IPK di luar rentang dan berupa huruf, penghasilan negatif, nomor dokumen duplikat, verifikasi bukan `y/n`, pencarian 1 karakter, data tidak ditemukan, kuota `0`, serta NIM tidak ditemukan pada Menu 7. Hasilnya dicatat pada Tabel 5.2.

**Tabel 5.2** Hasil Pengujian Validasi Input Error

| No | Kasus Uji Error | Masukan Salah lalu Perbaikan | Respons yang Diharapkan | Hasil Pengamatan di Terminal | Status |
| :-: | :--- | :--- | :--- | :--- | :-: |
| 1 | Pilihan menu di luar `1–8` | `9` | Menolak pilihan dan menampilkan ulang menu | `[!] Pilihan tidak valid! Silakan masukkan angka 1 sampai 8.` | **Berhasil** |
| 2 | NIM duplikat & non-angka | `260101`, `abc` → `260108` | Menolak duplikat dan huruf lalu menerima `260108` | Kedua kesalahan ditolak dengan pesan spesifik | **Berhasil** |
| 3 | Nama berisi angka | `12345` → `Tes Validasi` | Menolak nama angka lalu menerima huruf | `[!] Nama tidak valid! Gunakan huruf dan tidak boleh kosong atau berisi angka.` | **Berhasil** |
| 4 | IPK > 4.00 & berupa huruf | `4.50`, `abc` → `3.50` | Menolak rentang dan menangkap `ValueError` | Pesan rentang & pesan desimal tampil tanpa *crash* | **Berhasil** |
| 5 | Penghasilan negatif | `-500000` → `2000000` | Menolak angka negatif lalu meminta input ulang | `[!] Penghasilan tidak boleh bernilai negatif!` | **Berhasil** |
| 6 | Nomor dokumen duplikat & verif salah | `sg-001` → `SG-008`, `x` → `y` | Menolak duplikat (`SG-001`) dan verif selain `y/n` | Deteksi duplikat case-insensitive dan validasi `y/n` berjalan tepat | **Berhasil** |
| 7 | Pencarian 1 karakter & tidak ditemukan | `a` → `Zaky` | Menolak `< 2` karakter lalu tampilkan tidak ditemukan | `[!] Kata kunci pencarian minimal 2 karakter!` lalu `'zaky' tidak ditemukan.` | **Berhasil** |
| 8 | Kuota `0` & NIM gugur tidak ada | Kuota `0` → `3`; NIM `999999` → `0` | Menolak kuota `< 1` dan NIM tak terdaftar; `0` membatalkan | Pesan validasi tampil dan pembatalan `0` berjalan bersih | **Berhasil** |

### 5.3 Bukti Output Terminal Pengujian Menu 1 sampai 8
Berikut salinan keluaran terminal secara utuh dari pengujian fungsional Menu 1 sampai 8:

```text
=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
==================================================================================================================================
No   NIM       Nama Mahasiswa       IPK    Penghasilan    Bukti Penghasilan           Skor   Status       Benefit (/smt)
==================================================================================================================================
1    260101    Andi Pratama         3.65   Rp2,500,000    Slip Gaji (SG-001) [SAH]    78.0   LOLOS        Parsial (Rp3.500.000)
2    260102    Siti Aminah          3.80   Rp1,800,000    SKTM (SKTM-002) [SAH]       88.0   LOLOS        Penuh (Rp6.000.000)
3    260103    Budi Santoso         3.10   Rp2,200,000    Slip Gaji (SG-003) [SAH]    0.0    TIDAK LOLOS  -
4    260104    Dewi Lestari         3.45   Rp4,500,000    Slip Gaji (SG-004) [SAH]    0.0    TIDAK LOLOS  -
5    260105    Rizky Ramadhan       3.90   Rp2,900,000    RT/RW (SKP-005) [SAH]       79.0   LOLOS        Parsial (Rp3.500.000)
==================================================================================================================================
Keterangan: Kuota = 3 Penerima (3 LOLOS, 0 CADANGAN, 2 TIDAK LOLOS, 0 GUGUR)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- INPUT DATA PENDAFTAR BARU ---
Masukkan NIM (angka saja): Masukkan Nama Lengkap: Masukkan IPK (0.00 - 4.00): Masukkan Penghasilan Ortu (contoh: 2500000): 
Pilih Bukti Penghasilan:
  (Fungsi nomor dokumen: jejak audit berkas, anti-duplikasi, & pencarian di Menu 3)
  1. Slip Gaji        (Contoh nomor: SG-006)
  2. SKTM             (Contoh nomor: SKTM-006)
  3. Surat Ket. RT/RW (Contoh nomor: SKP-006)
  4. Tidak Ada
Pilihan bukti (1-4): Masukkan Nomor/Kode Dokumen (4-15 karakter, wajib ada angka): Hasil verifikasi panitia - apakah bukti sesuai & sah? (y/n): 
[✓] Data Fajar Nugroho berhasil ditambahkan!
    Bukti         -> Slip Gaji (SG-006) [SAH]
    Hasil Seleksi -> Skor: 85.0 | Status: LOLOS | Benefit: Penuh (Rp6.000.000)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- INPUT DATA PENDAFTAR BARU ---
Masukkan NIM (angka saja): Masukkan Nama Lengkap: Masukkan IPK (0.00 - 4.00): Masukkan Penghasilan Ortu (contoh: 2500000): 
Pilih Bukti Penghasilan:
  (Fungsi nomor dokumen: jejak audit berkas, anti-duplikasi, & pencarian di Menu 3)
  1. Slip Gaji        (Contoh nomor: SG-006)
  2. SKTM             (Contoh nomor: SKTM-006)
  3. Surat Ket. RT/RW (Contoh nomor: SKP-006)
  4. Tidak Ada
Pilihan bukti (1-4): Masukkan Nomor/Kode Dokumen (4-15 karakter, wajib ada angka): Hasil verifikasi panitia - apakah bukti sesuai & sah? (y/n): 
[✓] Data Rina Melati berhasil ditambahkan!
    Bukti         -> SKTM (SKTM-007) [DITOLAK]
    Hasil Seleksi -> Skor: 0.0 | Status: TIDAK LOLOS (Bukti penghasilan ditolak panitia)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- PENCARIAN DATA PENDAFTAR (LINEAR SEARCH) ---
Masukkan NIM, Nama, atau Nomor Dokumen yang dicari: 
[✓] Data Ditemukan:
    - NIM: 260102 | Nama: Siti Aminah | IPK: 3.80 | Penghasilan: Rp1,800,000 | Bukti: SKTM (SKTM-002) [SAH] | Skor: 88.0 | Status: LOLOS | Benefit: Penuh (Rp6.000.000)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
[✓] Data berhasil diurutkan berdasarkan Peringkat Tertinggi (Bubble Sort)!

==================================================================================================================================
No   NIM       Nama Mahasiswa       IPK    Penghasilan    Bukti Penghasilan           Skor   Status       Benefit (/smt)
==================================================================================================================================
1    260102    Siti Aminah          3.80   Rp1,800,000    SKTM (SKTM-002) [SAH]       88.0   LOLOS        Penuh (Rp6.000.000)
2    260106    Fajar Nugroho        3.75   Rp2,000,000    Slip Gaji (SG-006) [SAH]    85.0   LOLOS        Penuh (Rp6.000.000)
3    260105    Rizky Ramadhan       3.90   Rp2,900,000    RT/RW (SKP-005) [SAH]       79.0   LOLOS        Parsial (Rp3.500.000)
4    260101    Andi Pratama         3.65   Rp2,500,000    Slip Gaji (SG-001) [SAH]    78.0   CADANGAN     Menunggu Kuota
5    260107    Rina Melati          3.90   Rp1,500,000    SKTM (SKTM-007) [DITOLAK]   0.0    TIDAK LOLOS  -
6    260104    Dewi Lestari         3.45   Rp4,500,000    Slip Gaji (SG-004) [SAH]    0.0    TIDAK LOLOS  -
7    260103    Budi Santoso         3.10   Rp2,200,000    Slip Gaji (SG-003) [SAH]    0.0    TIDAK LOLOS  -
==================================================================================================================================
Keterangan: Kuota = 3 Penerima (3 LOLOS, 1 CADANGAN, 3 TIDAK LOLOS, 0 GUGUR)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
==========================================================================================
                          LAPORAN REKAPITULASI SELEKSI BEASISWA
==========================================================================================

[1] RINGKASAN STATISTIK & ANGGARAN
    Kuota Penerima Aktif    : 3 Mahasiswa
    Total Pendaftar         : 7 Mahasiswa
    - Lolos (Diterima)      : 3 Mahasiswa (42.9%) -> Penuh: 2 | Parsial: 1
    - Cadangan              : 1 Mahasiswa
    - Tidak Lolos           : 3 Mahasiswa
    - Gugur                 : 0 Mahasiswa
    Rata-rata IPK           : 3.65
    Peringkat 1 Sementara   : Siti Aminah (NIM: 260102 | Skor: 88.0 | IPK: 3.80)
    Total Estimasi Anggaran : Rp15,500,000 / semester

[2] KETENTUAN SKEMA BENEFIT BEASISWA
    - Beasiswa Penuh   (Skor >= 85.0) : Rp6,000,000 / semester (Bantuan UKT 100% + Uang Saku)
    - Beasiswa Parsial (Skor <  85.0) : Rp3,500,000 / semester (Bantuan UKT 50% + Biaya Buku)

------------------------------------------------------------------------------------------
[3] DAFTAR PENERIMA BEASISWA (STATUS: LOLOS)
------------------------------------------------------------------------------------------
  1. Siti Aminah (NIM: 260102) - Peringkat 1
     Data Diri  : IPK 3.80 | Penghasilan Ortu: Rp1,800,000 | Skor: 88.0
     Bukti      : SKTM (SKTM-002) [SAH]
     Benefit    : Beasiswa Penuh - Rp6,000,000/smt (Bantuan UKT 100% + Uang Saku)
     Keterangan : Memenuhi seluruh syarat
  2. Fajar Nugroho (NIM: 260106) - Peringkat 2
     Data Diri  : IPK 3.75 | Penghasilan Ortu: Rp2,000,000 | Skor: 85.0
     Bukti      : Slip Gaji (SG-006) [SAH]
     Benefit    : Beasiswa Penuh - Rp6,000,000/smt (Bantuan UKT 100% + Uang Saku)
     Keterangan : Memenuhi seluruh syarat
  3. Rizky Ramadhan (NIM: 260105) - Peringkat 3
     Data Diri  : IPK 3.90 | Penghasilan Ortu: Rp2,900,000 | Skor: 79.0
     Bukti      : RT/RW (SKP-005) [SAH]
     Benefit    : Beasiswa Parsial - Rp3,500,000/smt (Bantuan UKT 50% + Biaya Buku)
     Keterangan : Memenuhi seluruh syarat

------------------------------------------------------------------------------------------
[4] DAFTAR CADANGAN (STATUS: CADANGAN)
------------------------------------------------------------------------------------------
  1. Andi Pratama (NIM: 260101) - Peringkat 4
     Data Diri  : IPK 3.65 | Penghasilan Ortu: Rp2,500,000 | Skor: 78.0
     Bukti      : Slip Gaji (SG-001) [SAH]
     Benefit    : Menunggu kuota aktif (estimasi Beasiswa Parsial (Rp3,500,000/smt) jika naik menjadi LOLOS)
     Keterangan : Memenuhi seluruh syarat (di luar kuota aktif 3)

  Keterangan Daftar Cadangan:
  Peserta CADANGAN telah memenuhi seluruh syarat (IPK >= 3.25, Penghasilan < Rp3.000.000,
  dan Bukti SAH), namun peringkat skornya di luar kuota aktif. Peserta cadangan otomatis
  naik menjadi LOLOS beserta benefitnya sesuai urutan peringkat jika:
    a) Kuota penerima ditambah melalui Menu 6 (Atur Kuota), atau
    b) Ada penerima LOLOS yang mengundurkan diri / didiskualifikasi melalui Menu 7.

------------------------------------------------------------------------------------------
[5] DAFTAR TIDAK LOLOS & GUGUR
------------------------------------------------------------------------------------------
  1. Rina Melati (NIM: 260107) - Status: TIDAK LOLOS
     Data Diri  : IPK 3.90 | Penghasilan Ortu: Rp1,500,000 | Skor: 0.0
     Bukti      : SKTM (SKTM-007) [DITOLAK]
     Benefit    : Tidak menerima benefit
     Keterangan : Bukti penghasilan ditolak panitia
  2. Dewi Lestari (NIM: 260104) - Status: TIDAK LOLOS
     Data Diri  : IPK 3.45 | Penghasilan Ortu: Rp4,500,000 | Skor: 0.0
     Bukti      : Slip Gaji (SG-004) [SAH]
     Benefit    : Tidak menerima benefit
     Keterangan : Penghasilan >= Rp3.000.000
  3. Budi Santoso (NIM: 260103) - Status: TIDAK LOLOS
     Data Diri  : IPK 3.10 | Penghasilan Ortu: Rp2,200,000 | Skor: 0.0
     Bukti      : Slip Gaji (SG-003) [SAH]
     Benefit    : Tidak menerima benefit
     Keterangan : IPK < 3.25
==========================================================================================

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- ATUR KUOTA PENERIMA BEASISWA ---
Kuota saat ini: 3 Mahasiswa
Masukkan kuota penerima baru (minimal 1): 
[✓] Kuota berhasil diubah menjadi 2 Mahasiswa!
    Status diperbarui -> LOLOS: 2 | CADANGAN: 2

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 2 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- PROSES PENGUNDURAN DIRI / DISKUALIFIKASI PESERTA ---
Daftar peserta aktif (LOLOS / CADANGAN):
  - NIM: 260102 | Nama: Siti Aminah | Skor: 88.0 | Status: LOLOS
  - NIM: 260106 | Nama: Fajar Nugroho | Skor: 85.0 | Status: LOLOS
  - NIM: 260105 | Nama: Rizky Ramadhan | Skor: 79.0 | Status: CADANGAN
  - NIM: 260101 | Nama: Andi Pratama | Skor: 78.0 | Status: CADANGAN
Masukkan NIM peserta yang gugur (atau ketik 0 untuk batal): 
Pilih Alasan:
  1. Mengundurkan diri
  2. Diskualifikasi (data/berkas tidak valid saat verifikasi ulang)
Pilihan alasan (1-2): 
[✓] Peserta Siti Aminah (260102) ditandai GUGUR (Mengundurkan diri).
    [↑] Pengganti otomatis dari CADANGAN -> LOLOS: Rizky Ramadhan (260105) | Skor: 79.0 | Benefit: Parsial (Rp3.500.000)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 2 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): Terima kasih. Program selesai.
```

### 5.4 Bukti Output Terminal Pengujian Validasi Input Error
Berikut salinan keluaran terminal secara utuh dari pengujian validasi input error:

```text
=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): [!] Pilihan tidak valid! Silakan masukkan angka 1 sampai 8.

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- INPUT DATA PENDAFTAR BARU ---
Masukkan NIM (angka saja): [!] NIM '260101' sudah terdaftar!
Masukkan NIM (angka saja): [!] NIM harus berupa angka (4-15 digit) dan tidak boleh kosong!
Masukkan NIM (angka saja): Masukkan Nama Lengkap: [!] Nama tidak valid! Gunakan huruf dan tidak boleh kosong atau berisi angka.
Masukkan Nama Lengkap: Masukkan IPK (0.00 - 4.00): [!] IPK harus berada di rentang 0.00 sampai 4.00!
Masukkan IPK (0.00 - 4.00): [!] Input tidak valid! Masukkan angka desimal (contoh: 3.50).
Masukkan IPK (0.00 - 4.00): Masukkan Penghasilan Ortu (contoh: 2500000): [!] Penghasilan tidak boleh bernilai negatif!
Masukkan Penghasilan Ortu (contoh: 2500000): 
Pilih Bukti Penghasilan:
  (Fungsi nomor dokumen: jejak audit berkas, anti-duplikasi, & pencarian di Menu 3)
  1. Slip Gaji        (Contoh nomor: SG-006)
  2. SKTM             (Contoh nomor: SKTM-006)
  3. Surat Ket. RT/RW (Contoh nomor: SKP-006)
  4. Tidak Ada
Pilihan bukti (1-4): Masukkan Nomor/Kode Dokumen (4-15 karakter, wajib ada angka): [!] Nomor dokumen 'SG-001' sudah pernah digunakan pendaftar lain!
Masukkan Nomor/Kode Dokumen (4-15 karakter, wajib ada angka): Hasil verifikasi panitia - apakah bukti sesuai & sah? (y/n): [!] Masukkan 'y' jika bukti sah/sesuai, atau 'n' jika bukti ditolak.
Hasil verifikasi panitia - apakah bukti sesuai & sah? (y/n): 
[✓] Data Tes Validasi berhasil ditambahkan!
    Bukti         -> Slip Gaji (SG-008) [SAH]
    Hasil Seleksi -> Skor: 80.0 | Status: LOLOS | Benefit: Parsial (Rp3.500.000)

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- PENCARIAN DATA PENDAFTAR (LINEAR SEARCH) ---
Masukkan NIM, Nama, atau Nomor Dokumen yang dicari: [!] Kata kunci pencarian minimal 2 karakter!
Masukkan NIM, Nama, atau Nomor Dokumen yang dicari: [!] Data dengan kata kunci 'zaky' tidak ditemukan.

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- ATUR KUOTA PENERIMA BEASISWA ---
Kuota saat ini: 3 Mahasiswa
Masukkan kuota penerima baru (minimal 1): [!] Kuota penerima harus minimal 1!
Masukkan kuota penerima baru (minimal 1): 
[✓] Kuota berhasil diubah menjadi 3 Mahasiswa!
    Status diperbarui -> LOLOS: 3 | CADANGAN: 1

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): 
--- PROSES PENGUNDURAN DIRI / DISKUALIFIKASI PESERTA ---
Daftar peserta aktif (LOLOS / CADANGAN):
  - NIM: 260101 | Nama: Andi Pratama | Skor: 78.0 | Status: CADANGAN
  - NIM: 260102 | Nama: Siti Aminah | Skor: 88.0 | Status: LOLOS
  - NIM: 260105 | Nama: Rizky Ramadhan | Skor: 79.0 | Status: LOLOS
  - NIM: 260108 | Nama: Tes Validasi | Skor: 80.0 | Status: LOLOS
Masukkan NIM peserta yang gugur (atau ketik 0 untuk batal): [!] NIM '999999' tidak ditemukan!
Masukkan NIM peserta yang gugur (atau ketik 0 untuk batal): Proses dibatalkan.

=== SISTEM SELEKSI PENERIMAAN BEASISWA ===
    (Kuota Penerima Aktif: 3 Mahasiswa)
1. Tampilkan Semua Data Pendaftar
2. Tambah Data Pendaftar Baru
3. Cari Pendaftar (Linear Search)
4. Urutkan Peringkat Skor (Bubble Sort)
5. Laporan Rekapitulasi Seleksi
6. Atur Kuota Penerima Beasiswa
7. Proses Pengunduran Diri / Diskualifikasi
8. Keluar
Pilih menu (1-8): Terima kasih. Program selesai.
```

---

## BAB VI ANALISIS PERCABANGAN DAN PERULANGAN

### 6.1 Penggunaan Percabangan
Pengambilan keputusan di dalam `main.py` memanfaatkan tiga bentuk percabangan. Percabangan majemuk `if-elif-else` berada pada `main()` (baris 700–718) untuk memetakan pilihan menu `"1"` sampai `"8"` serta menolak input di luar rentang pada blok `else`, dan juga muncul di `tampilkan_data()` maupun `laporan_rekapitulasi()` saat mengelompokkan empat status (`LOLOS`, `CADANGAN`, `GUGUR`, `TIDAK LOLOS`).

Percabangan dua arah `if-else` digunakan di `hitung_seleksi()` (baris 299–316) untuk membedakan peserta yang memenuhi ketiga syarat kelayakan dari peserta tidak lolos, di `perbarui_status_kuota()` (baris 341–344) untuk memisahkan `LOLOS` dan `CADANGAN` berdasarkan `kuota_beasiswa`, serta di `laporan_rekapitulasi()` saat menampilkan peringkat pertama sementara. Sementara itu, percabangan tunggal `if` dipakai pada validasi format NIM, nama, nomor dokumen, pemeriksaan *tie-breaker* di `lebih_unggul()`, pencocokan *linear search*, serta pemicu *swap* dan *early exit* di `urutkan_peringkat()`.

### 6.2 Penggunaan Operator Aritmatika, Perbandingan, dan Logika
Pemrosesan skor, evaluasi syarat, pembandingan peringkat, dan penghitungan anggaran memanfaatkan empat kelompok operator dasar Python sebagaimana dirangkum pada Tabel 6.1.

**Tabel 6.1** Pemetaan Penggunaan Operator pada `main.py`

| Kelompok Operator | Simbol Operator | Contoh Penerapan di Dalam Kode |
| :--- | :--- | :--- |
| Aritmatika | `*`, `+`, `-`, `/`, `+=` | Rumus skor `round((ipk * 20) + ((3000000 - penghasilan) / 100000), 1)`, pembuat garis `"=" * 90`, akumulasi `total_ipk += list_ipk[i]` dan `total_dana += nominal`, rata-rata `round(total_ipk, 4) / total_pendaftar`, serta persentase `(jumlah_lolos / total_pendaftar) * 100`. |
| Perbandingan | `>=`, `<`, `<=`, `>`, `==`, `!=` | Syarat seleksi `ipk >= 3.25` dan `penghasilan < 3000000`, batas validasi `0.0 <= ipk <= 4.0`, `len(target) >= 2`, `kuota_baru >= 1`, penentuan benefit `skor >= 85.0`, serta pembandingan peringkat di `lebih_unggul()`. |
| Logika | `and`, `or`, `not` | Penggabungan tiga syarat kelayakan (`ipk >= 3.25 and penghasilan < 3000000 and bukti_sah`), pencarian tiga kolom di `cari_pendaftar()` memakai `or`, validasi karakter kode dokumen, serta pengecekan `if not ada_tukar:`. |
| Keanggotaan | `in`, `not in` | Pengecekan NIM ganda (`nim in list_nim`), anti-duplikasi nomor dokumen (`penanda in bukti.upper()`), validasi jenis bukti (`pilih_bukti in jenis_map`), serta deteksi peserta promosi dari cadangan (`list_nim[i] not in lolos_sebelum`). |

### 6.3 Penggunaan Perulangan dan Optimasi *Early Exit*
Program menggabungkan perulangan `while True` berpasangan dengan `break` dan perulangan `for ... in range(...)`. Pola `while True` digunakan pada menu utama `main()` serta setiap blok validasi input (NIM, nama, IPK, penghasilan, bukti dan nomor dokumen, verifikasi panitia, kata kunci pencarian minimal 2 karakter, kuota baru, dan konfirmasi pengunduran diri) agar kesalahan pengguna langsung diminta ulang hingga sah.

Perulangan `for` tunggal dipakai untuk menelusuri seluruh data dari indeks `0` hingga akhir pada `tampilkan_data()`, `cari_pendaftar()`, `atur_kuota()`, `proses_pengunduran_diri()`, dan penghitungan statistik dengan kompleksitas waktu $O(n)$. Khusus pada algoritma pengurutan `urutkan_peringkat()`, dipakai perulangan bersarang (*nested loop*) dengan optimasi *early exit* melalui variabel boolean `ada_tukar`. Di awal setiap iterasi luar `i`, `ada_tukar` diset `False` dan berubah menjadi `True` hanya jika terjadi pertukaran pada iterasi dalam `j`. Jika satu putaran penuh selesai tanpa pertukaran (`if not ada_tukar: break`), program langsung berhenti karena seluruh elemen dipastikan sudah terurut. Dengan optimasi ini, kompleksitas kasus terbaik (*best case*) membaik menjadi $\Theta(n)$, sedangkan kasus terburuknya (*worst case*) tetap $O(n^2)$.

### 6.4 Penanganan Eksepsi (`try-except ValueError`)
Konversi masukan teks ke tipe numerik melalui `float(input(...))` dan `int(input(...))` berisiko menimbulkan `ValueError` apabila pengguna mengetikkan huruf, simbol, atau pemisah ribuan. Pada `main.py`, seluruh titik konversi angka—yaitu input IPK (baris 191–197), input penghasilan orang tua (baris 201–207), dan input kuota penerima baru di `atur_kuota()` (baris 354–360)—dibungkus dalam blok `try-except ValueError`. Ketika kesalahan format terjadi, program menangkap eksepsi, mencetak pesan panduan yang jelas, dan kembali meminta masukan melalui loop `while True` tanpa menghentikan aplikasi maupun menghilangkan data yang sudah tersimpan.

---

## BAB VII KESIMPULAN DAN SARAN

### 7.1 Kesimpulan
Berdasarkan hasil perancangan, implementasi kode, dan pengujian terhadap berkas `main.py`, dapat ditarik tiga kesimpulan utama:
1. Aplikasi Sistem Seleksi Penerimaan Beasiswa telah berhasil dibangun menggunakan Python 3 murni tanpa pernyataan `import`, dengan struktur modular untuk tiga anggota kelompok dan delapan menu interaktif yang lengkap.
2. Penerapan sembilan *parallel list* yang selalu disinkronkan memungkinkan sistem menangani seluruh proses bisnis seleksi secara terpadu, mulai dari verifikasi bukti penghasilan dan anti-duplikasi nomor dokumen, pembatasan kuota penerima, perhitungan benefit beasiswa berjenjang dan total anggaran, hingga promosi otomatis dari daftar cadangan saat kuota berubah atau penerima mengundurkan diri.
3. Pengujian *black-box* terhadap Menu 1 sampai 8 serta seluruh skenario validasi input error (termasuk pencarian minimal 2 karakter dan *early exit* pada *bubble sort*) menunjukkan program berjalan sesuai rancangan tanpa menghasilkan *runtime error*.

### 7.2 Saran
Untuk pengembangan lanjutan di luar batasan tugas mata kuliah Algoritma Pemrograman ini, beberapa peningkatan yang dapat dilakukan antara lain:
1. Menambahkan penyimpanan data persisten ke berkas eksternal (seperti CSV, JSON, atau basis data SQLite) agar data pendaftar, perubahan kuota, dan status pengunduran diri tetap tersimpan setelah program ditutup.
2. Menyediakan fitur ubah data (*update*) bagi panitia apabila diperlukan koreksi IPK, penghasilan, atau status verifikasi dokumen tanpa harus menginput ulang peserta.
3. Menerapkan antarmuka grafis (GUI) atau berbasis web disertai unggah berkas PDF/gambar sungguhan untuk dokumen slip gaji dan SKTM apabila sistem akan digunakan pada skala kampus yang lebih besar.

---

## DAFTAR PUSTAKA

1. Python Software Foundation. (2026). *The Python Tutorial – Python 3 Documentation*. Diakses dari https://docs.python.org/3/tutorial/
2. Python Software Foundation. (2026). *Built-in Functions and Errors and Exceptions – Python 3 Documentation*. Diakses dari https://docs.python.org/3/library/functions.html
3. W3Schools. (2026). *Python Tutorial: Lists, Conditions, While Loops, For Loops, Functions, and Try Except*. Diakses dari https://www.w3schools.com/python/

---

## LAMPIRAN

Berikut adalah *source code* lengkap berkas `main.py` versi final yang digunakan pada Sistem Seleksi Penerimaan Beasiswa.

```python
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
```
