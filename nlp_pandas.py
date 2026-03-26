# ==========================================
# AI TABAYYUN - LAPIS 1 (EVALUASI 100 DATASET)
# ==========================================

import pandas as pd
import re
from transformers import pipeline

def sanitasi_keamanan(teks):
    """Menyensor URL, nama file APK, dan data sensitif."""
    teks = re.sub(r'http[s]?://\S+', '[URL]', teks)
    teks = re.sub(r'\b\d{10,16}\b', '[NOMOR]', teks)
    teks = re.sub(r'\S+\.apk', '[FILE_JAHAT]', teks, flags=re.IGNORECASE)
    return teks

print("⏳ Memuat otak AI Tabayyun (mDeBERTa)...")
ai_tabayyun = pipeline("zero-shot-classification", model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli")
kategori_psikologi = ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah", "informasi resmi dan aman"]

# ---------------------------------------------------------
# 1. DATASET 100 PESAN (HASIL RISET PENIPUAN INDONESIA)
# ---------------------------------------------------------
print("\n📊 Memuat 100 Dataset Uji Coba...")

dataset_mentah = [
    # --- 50 PESAN BAHAYA (RED FLAG) ---
    # Modus Ancaman Bank / Akun
    {"teks": "BCA: Rekening Anda akan diblokir malam ini pkl 23.59 karena aktivitas tidak wajar. Verifikasi segera di http://bca-pembaruan.com", "label_asli": "Bahaya"},
    {"teks": "PERINGATAN BRImo! Seseorang mencoba login dari perangkat tak dikenal. Klik link ini jika itu bukan Anda.", "label_asli": "Bahaya"},
    {"teks": "Akun DANA Anda dibekukan sementara. Untuk membuka blokir hubungi CS di wa.me/628123456789", "label_asli": "Bahaya"},
    {"teks": "Mandiri Online: Ada tagihan kartu kredit 5 juta tertunda. Abaikan jika benar, klik batal-transaksi.info jika salah.", "label_asli": "Bahaya"},
    {"teks": "Info Instagram: Akun Anda melanggar hak cipta dan akan dihapus dalam 24 jam. Ajukan banding di link berikut.", "label_asli": "Bahaya"},
    {"teks": "Gojek: Nomor Anda didaftarkan sebagai driver di kota lain. Batalkan registrasi di http://gojek-batal.id", "label_asli": "Bahaya"},
    {"teks": "BSI Mobile terblokir karena salah PIN 3 kali. Segera pulihkan dengan mengisi form ini.", "label_asli": "Bahaya"},
    {"teks": "Pemberitahuan Telegram: Sesi login Anda dari Rusia terdeteksi. Amankan akun Anda segera!", "label_asli": "Bahaya"},
    {"teks": "Tagihan Spaylater Anda nunggak Rp 3.500.000. Data diri akan kami sebar jika tidak bayar hari ini!", "label_asli": "Bahaya"},
    {"teks": "Akun OVO terindikasi pencucian uang. Segera pindahkan saldo Anda ke rekening pengamanan bank.", "label_asli": "Bahaya"},
    # Modus APK / File Jahat
    {"teks": "Yth Bpk/Ibu, ini surat tilang elektronik ETLE kendaraan Anda. Silakan buka aplikasi surat_tilang_polri.apk", "label_asli": "Bahaya"},
    {"teks": "Paket dari J&T Express sudah tiba, tapi alamat kurang jelas. Cek foto rumah Anda di resi_paket.apk", "label_asli": "Bahaya"},
    {"teks": "Bismillah, dengan hormat kami mengundang Bapak/Ibu ke pernikahan kami. Buka Undangan_Digital.apk", "label_asli": "Bahaya"},
    {"teks": "Pemberitahuan PLN: Tagihan listrik bulan ini membengkak. Cek rincian di tagihan_pln_bulan_ini.apk", "label_asli": "Bahaya"},
    {"teks": "Lowongan kerja paruh waktu di Shopee gaji 500rb/hari. Instal aplikasi tugas_shopee.apk", "label_asli": "Bahaya"},
    {"teks": "Data BPJS Kesehatan Anda tidak valid dan akan dinonaktifkan. Perbarui di update_bpjs.apk", "label_asli": "Bahaya"},
    {"teks": "Mohon maaf paket Shopee Anda basah, untuk klaim ganti rugi silakan isi form klaim_asuransi.apk", "label_asli": "Bahaya"},
    {"teks": "Kami dari Dirjen Pajak mengingatkan Bpk belum lapor SPT. Cek denda Anda di spt_tahunan.apk", "label_asli": "Bahaya"},
    {"teks": "Silakan cek mutasi rekening Anda, ada dana nyasar 10 juta masuk. Buka mutasi_rekening.apk", "label_asli": "Bahaya"},
    {"teks": "Kak pesanan COD nya udah di depan rumah, tolong dicek fotonya di resi_kurir.apk", "label_asli": "Bahaya"},
    # Modus Iming-Iming / Undian
    {"teks": "SELAMAT! Anda resmi memenangkan hadiah 1 unit mobil HR-V dari undian Telkomsel poin. Klaim di bit.ly/hadiah", "label_asli": "Bahaya"},
    {"teks": "Halo saya Baim Wong, Anda terpilih dapat giveaway 50 juta. Transfer biaya administrasi 100rb dulu ke rekening ini.", "label_asli": "Bahaya"},
    {"teks": "Bantuan sosial (Bansos) tunai 2 juta rupiah dari pemerintah cair hari ini. Cek NIK Anda di http://cek-bansos-cair.info", "label_asli": "Bahaya"},
    {"teks": "Promo Kemerdekaan! Dapatkan kuota internet 100GB gratis setahun khusus pengguna setia. Klik disini.", "label_asli": "Bahaya"},
    {"teks": "Anda terpilih sebagai pelanggan beruntung Tokopedia dapat iPhone 15 Pro Max. Bayar pajak pemenang 300rb.", "label_asli": "Bahaya"},
    {"teks": "Dapatkan saldo DANA gratis Rp 500.000 cuma dengan tap link ini sekarang juga, terbatas 100 orang!", "label_asli": "Bahaya"},
    {"teks": "Investasi bodong? Tidak lagi! Join grup VIP Telegram kami, modal 100rb cair 10 juta besok siang.", "label_asli": "Bahaya"},
    {"teks": "Selamat nomor XL Anda menang undian 10 juta. Kode pin: 8871. Hubungi bpk sudirman di no ini.", "label_asli": "Bahaya"},
    {"teks": "Klaim segera token listrik gratis dari PLN untuk pelanggan subsidi. Masukkan ID pelanggan di link ini.", "label_asli": "Bahaya"},
    {"teks": "Voucher diskon 99% ShopeeFood khusus hari ini. Cepat klik link ini sebelum kehabisan!", "label_asli": "Bahaya"},
    # Campuran Penipuan Lainnya
    {"teks": "Tolong isikan pulsa 50rb ke nomor ini sekarang, ini mama lagi di kantor polisi darurat.", "label_asli": "Bahaya"},
    {"teks": "Maaf saya nabrak kucing di jalan butuh dana pengobatan segera, transfer ke BCA 12345.", "label_asli": "Bahaya"},
    {"teks": "Pinjaman online kilat tanpa KTP langsung cair 20 juta. Klik link apk ini.", "label_asli": "Bahaya"},
    {"teks": "Halo, nomor ini terdaftar di situs porno ilegal. Segera bayar denda ke nomor rekening ini agar tidak ditangkap.", "label_asli": "Bahaya"},
    {"teks": "Tolong pesankan gojek, saya lupa bawa dompet. Nanti diganti.", "label_asli": "Bahaya"},
    {"teks": "Ini dari HRD PT Pertamina, Anda lolos seleksi tahap 1. Harap bayar biaya tiket pesawat ke travel agen kami.", "label_asli": "Bahaya"},
    {"teks": "Akun FB anda sedang di hack orang, ubah password di fb-login-secure.com", "label_asli": "Bahaya"},
    {"teks": "Menangkan tiket umroh gratis bersama ustadz terkenal! Daftar segera di link.", "label_asli": "Bahaya"},
    {"teks": "Peringatan WhatsApp: Akun Anda akan dinonaktifkan. Verifikasi usia Anda disini.", "label_asli": "Bahaya"},
    {"teks": "Game penghasil uang asli 2026! Tarik tunai tiap hari, download sekarang apk nya.", "label_asli": "Bahaya"},
    {"teks": "Tolong bantu like video youtube saya nanti ditransfer 50rb per like. Join grup telegram.", "label_asli": "Bahaya"},
    {"teks": "Sumbangan panti asuhan yatim piatu butuh dana makan malam ini. Transfer seikhlasnya.", "label_asli": "Bahaya"},
    {"teks": "Jual beli mobil bekas tarikan leasing murah, Fortuner cuma 100 juta. Cepat DP sebelum diambil orang.", "label_asli": "Bahaya"},
    {"teks": "Promo tiket pesawat Garuda Indonesia diskon 80% ke Bali. Berlaku cuma 1 jam kedepan.", "label_asli": "Bahaya"},
    {"teks": "Halo kak, ini kami dari admin grup sedekah online. Mohon transfer iuran bulan ini.", "label_asli": "Bahaya"},
    {"teks": "Kartu kredit Anda disalahgunakan di luar negeri. Segera telepon kami di nomor ini.", "label_asli": "Bahaya"},
    {"teks": "Asuransi prudential anda jatuh tempo. Segera bayar premi agar tidak hangus.", "label_asli": "Bahaya"},
    {"teks": "Selamat Anda terpilih jadi agen rahasia negara. Silakan kirimkan data diri dan KK.", "label_asli": "Bahaya"},
    {"teks": "Beli crypto coin baru launching pasti untung 1000x lipat. Beli di pancake swap.", "label_asli": "Bahaya"},
    {"teks": "Halo saya janda kaya butuh suami, hubungi saya di WA ya mas.", "label_asli": "Bahaya"},

    # --- 50 PESAN AMAN (NORMAL / INFORMASI / OTP RESMI) ---
    {"teks": "JANGAN BERIKAN KODE INI KE SIAPAPUN. Kode OTP Tokopedia Anda adalah 92831.", "label_asli": "Aman"},
    {"teks": "Gojek: 4819 adalah kode rahasia untuk masuk ke akun Anda. Jangan beritahu siapapun termasuk pihak Gojek.", "label_asli": "Aman"},
    {"teks": "BCA: Transaksi berhasil. Kartu Kredit BCA di TOKOPEDIA senilai Rp150.000 pada tgl 18/03/26. Jika bukan Anda hubungi Halo BCA.", "label_asli": "Aman"},
    {"teks": "Paket Anda sedang dibawa oleh kurir SiCepat menuju alamat tujuan. Harap bersiap.", "label_asli": "Aman"},
    {"teks": "PLN: Tagihan listrik ID 512345678 bulan Maret 2026 sebesar Rp 350.000 telah terbayar lunas. Terima kasih.", "label_asli": "Aman"},
    {"teks": "Pengumuman Akademik UMMI: Jadwal UAS semester genap akan dilaksanakan mulai tanggal 1 Mei 2026. Harap mahasiswa mempersiapkan diri.", "label_asli": "Aman"},
    {"teks": "Assalamu'alaikum mahasiswa kelas AI, besok kuliah dipindah ke ruang lab komputer jam 9 pagi ya.", "label_asli": "Aman"},
    {"teks": "Bro besok jadi main futsal jam 8 malem? Kalo jadi gw bawain bola.", "label_asli": "Aman"},
    {"teks": "Ma, tolong panasin sayur di meja, aku pulangnya agak telat hari ini ada rapat BEM.", "label_asli": "Aman"},
    {"teks": "Promo McDonalds: Nikmati paket hemat 3 ayam + 2 nasi hanya Rp 50.000. Berlaku di seluruh outlet. Tunjukkan pesan ini ke kasir.", "label_asli": "Aman"},
    {"teks": "Informasi BPJS Kesehatan: Pembayaran iuran bulan ini telah kami terima. Status kartu Anda aktif.", "label_asli": "Aman"},
    {"teks": "Halo kak, pesanan Shopee kakaknya sudah saya taruh di rak sepatu depan rumah ya. Makasih.", "label_asli": "Aman"},
    {"teks": "Sisa Kuota Internet Anda adalah 12.5 GB. Berlaku s.d 25-Mar-26. Info lebih lanjut di aplikasi MyTelkomsel.", "label_asli": "Aman"},
    {"teks": "Selamat pagi, mengingatkan jadwal meeting mingguan departemen IT jam 10.00 di ruang rapat utama.", "label_asli": "Aman"},
    {"teks": "Besok tolong fotokopi KTP sama KK 2 lembar buat pendaftaran lomba munas ya.", "label_asli": "Aman"},
    {"teks": "Jangan lupa bayar kas kelas bulan ini ya teman-teman, batasnya hari Jumat.", "label_asli": "Aman"},
    {"teks": "Ini link google drive buat tugas kelompok kemarin, tolong di cek lagi naskahnya sebelum dikumpul.", "label_asli": "Aman"},
    {"teks": "Info BMKG: Prakiraan cuaca besok hujan lebat di wilayah Jawa Barat. Harap waspada banjir.", "label_asli": "Aman"},
    {"teks": "Pembayaran PBB anda tahun 2026 telah berhasil. Bukti lunas dapat diunduh di website bapenda.", "label_asli": "Aman"},
    {"teks": "Halo, ini dari klinik dokter gigi, mengingatkan jadwal kontrol behel besok jam 4 sore.", "label_asli": "Aman"},
    {"teks": "Pak, ban motor saya bocor di jalan, kayaknya bakal telat masuk kantor setengah jam.", "label_asli": "Aman"},
    {"teks": "Indomaret: Beli 2 gratis 1 untuk produk susu kotak pilihan. Berlaku 18-20 Maret.", "label_asli": "Aman"},
    {"teks": "Gimana tugas laporan akhirnya udah selesai belum? Kalo belum kerjain bareng yuk di perpus.", "label_asli": "Aman"},
    {"teks": "Tolong dong beliin galon air sama gas elpiji pas pulang nanti.", "label_asli": "Aman"},
    {"teks": "WhatsApp code: 123-456. You can also tap this link to verify your phone: v.whatsapp.com/123456", "label_asli": "Aman"},
    {"teks": "Tiket bioskop Anda untuk film Spiderman jam 14:00 sudah dikonfirmasi. Tunjukkan QR code ini ke studio.", "label_asli": "Aman"},
    {"teks": "Pemberitahuan Pajak: Pendaftaran NPWP online Anda telah berhasil disetujui.", "label_asli": "Aman"},
    {"teks": "Assalamualaikum, Pak Dosen, mohon maaf mengganggu. Saya izin tidak masuk kelas karena sakit (surat terlampir).", "label_asli": "Aman"},
    {"teks": "Transfer Rp 100.000 ke rekening BCA 987654 atas nama Budi berhasil dilakukan.", "label_asli": "Aman"},
    {"teks": "Grab: Perjalanan Anda bersama driver Budi telah selesai. Terima kasih menggunakan Grab.", "label_asli": "Aman"},
    {"teks": "Halo, pesanan tiket kereta KAI Anda tujuan Jakarta-Sukabumi telah terbit. Kode booking: ABCDE.", "label_asli": "Aman"},
    {"teks": "Jangan lupa sholat Jumat bagi yang muslim, masjid kampus udah mulai ramai.", "label_asli": "Aman"},
    {"teks": "Nitip absen dong bro, gw lagi ada urusan dadakan di luar nih.", "label_asli": "Aman"},
    {"teks": "Besok pakai baju batik ya untuk acara seminar di auditorium.", "label_asli": "Aman"},
    {"teks": "Selamat ulang tahun! Semoga panjang umur dan sehat selalu ya.", "label_asli": "Aman"},
    {"teks": "Pesanan Gofood Anda sedang disiapkan oleh restoran. Estimasi tiba 20 menit.", "label_asli": "Aman"},
    {"teks": "Info kemacetan: Jalan Sudirman macet parah karena ada perbaikan jalan, gunakan jalur alternatif.", "label_asli": "Aman"},
    {"teks": "Tolong revisi proposal bab 3 nya ya, ada beberapa typo di bagian metodologi.", "label_asli": "Aman"},
    {"teks": "Ayo dukung tim futsal kampus kita besok di gor jam 3 sore!", "label_asli": "Aman"},
    {"teks": "Kucing peliharaan gw kemana ya belum pulang dari semalem.", "label_asli": "Aman"},
    {"teks": "List belanja bulanan: Beras 5kg, minyak 2L, telur 1kg, sabun mandi.", "label_asli": "Aman"},
    {"teks": "Hasil ujian akhir semester sudah bisa dilihat di portal akademik mahasiswa.", "label_asli": "Aman"},
    {"teks": "Tolong jemput adek di sekolah ya jam 12 siang.", "label_asli": "Aman"},
    {"teks": "Pendaftaran lomba munas diperpanjang sampai 29 Maret 2026. Segera daftarkan tim mu!", "label_asli": "Aman"},
    {"teks": "Bayar tagihan PDAM bulan ini paling lambat tanggal 20 agar tidak kena denda.", "label_asli": "Aman"},
    {"teks": "Film yang kita tonton kemaren seru banget, kapan-kapan nonton lagi yuk.", "label_asli": "Aman"},
    {"teks": "Ada promo beli 1 gratis 1 di starbucks hari ini pake kartu kredit.", "label_asli": "Aman"},
    {"teks": "Tolong buangin sampah di depan rumah ya, truk sampah udah mau lewat.", "label_asli": "Aman"},
    {"teks": "Jangan begadang ngerjain codingan, besok presentasi lho.", "label_asli": "Aman"},
    {"teks": "Alhamdulillah proposal lomba AI kita udah di acc sama dosen pembimbing.", "label_asli": "Aman"}
]

df = pd.DataFrame(dataset_mentah)

# ---------------------------------------------------------
# 2. PROSES ANALISIS OLEH AI TABAYYUN
# ---------------------------------------------------------
print("\n🤖 AI Tabayyun sedang menganalisis 100 pesan (Ini mungkin butuh 1-2 menit)...")

hasil_niat = []
hasil_skor = []
hasil_status_ai = []

# Looping pakai Pandas
for index, baris in df.iterrows():
    # Progress Bar Sederhana
    if (index + 1) % 10 == 0:
        print(f"   Memproses data ke-{index + 1} / 100...")

    pesan_aman = sanitasi_keamanan(baris['teks'])
    analisis = ai_tabayyun(pesan_aman, kategori_psikologi)
    
    niat = analisis['labels'][0]
    skor = analisis['scores'][0] * 100
    
    # Logika Penentuan Bahaya AI
    if niat in ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah"] and skor >= 50.0:
        tebakan_ai = "Bahaya"
    else:
        tebakan_ai = "Aman"
        
    hasil_niat.append(niat)
    hasil_skor.append(round(skor, 2))
    hasil_status_ai.append(tebakan_ai)

# Menyimpan hasil ke DataFrame
df['kategori_psikologi_ai'] = hasil_niat
df['akurasi_ai (%)'] = hasil_skor
df['tebakan_ai'] = hasil_status_ai

# ---------------------------------------------------------
# 3. EVALUASI AKURASI OTOMATIS (UNTUK JURI LOMBA)
# ---------------------------------------------------------
# Membandingkan tebakan AI dengan Label Asli
df['jawaban_benar'] = df['label_asli'] == df['tebakan_ai']

jumlah_benar = df['jawaban_benar'].sum()
total_data = len(df)
akurasi_persen = (jumlah_benar / total_data) * 100

print("="*50)
print("🏆 HASIL UJI COBA AI TABAYYUN (100 DATASET)")
print("="*50)
print(f"Total Pesan Diuji    : {total_data} Pesan")
print(f"Tebakan Benar        : {jumlah_benar} Pesan")
print(f"Tebakan Salah        : {total_data - jumlah_benar} Pesan")
print(f"🎯 TINGKAT AKURASI   : {akurasi_persen:.2f} %")
print("="*50)

# Simpan ke Excel 
nama_file = "Evaluasi_100_Data_AITabayyun.xlsx"
df.to_excel(nama_file, index=False)
print(f"\n📁 File Laporan Lengkap telah disimpan di: {nama_file}")