# ==========================================
# AI TABAYYUN - LAPIS 1 (NLP DETEKSI MANIPULASI)
# ==========================================

import re
from transformers import pipeline

def sanitasi_keamanan(teks):
    """
    Fungsi untuk menyensor URL berbahaya dan data sensitif (No HP/Rekening)
    sebelum dianalisis oleh AI. (Mencegah senjata makan tuan)
    """
    # Sensor URL
    teks_bersih = re.sub(r'http[s]?://\S+', '[URL_DISENYAPKAN]', teks)
    # Sensor Nomor HP/Rekening (10-16 digit angka)
    teks_bersih = re.sub(r'\b\d{10,16}\b', '[NOMOR_SENSITIF]', teks_bersih)
    return teks_bersih

def muat_model_ai():
    """
    Menggunakan model Zero-Shot Multilingual. 
    Bisa mendeteksi kategori psikologis tanpa perlu ditraining dari nol!
    """
    print("⏳ Memuat otak AI Tabayyun... (Tunggu sebentar bre)")
    # Model ini sangat pintar untuk bahasa Indonesia
    classifier = pipeline("zero-shot-classification", 
                        model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli")
    print("✅ AI Tabayyun siap digunakan!\n")
    return classifier

# 1. Inisialisasi Model
ai_tabayyun = muat_model_ai()

# 2. Tentukan Kategori Psikologi (Ini inovasi lu!)
kategori_psikologi = [
    "ancaman pemblokiran", 
    "urgensi mendesak", 
    "iming-iming hadiah", 
    "informasi resmi dan aman"
]

# 3. Contoh Kasus (Mari kita tes!)
# 3. Mari kita tes pakai inputan lu sendiri!
print("="*50)
print("🔍 UJI COBA AI TABAYYUN SECARA LANGSUNG")
print("="*50)

while True:
    # Ini biar lu bisa ngetik pesan apa aja di terminal
    pesan = input("\n💬 Masukkan pesan SMS/WA (atau ketik 'keluar' untuk stop): ")
    
    if pesan.lower() == 'keluar':
        print("Mamatikan AI... Sampai jumpa bre!")
        break
        
    if not pesan.strip():
        continue
        
    # Tahap A: Keamanan Dulu (Sanitasi)
    pesan_aman = sanitasi_keamanan(pesan)
    
    # Tahap B: Analisis NLP
    hasil = ai_tabayyun(pesan_aman, kategori_psikologi)
    
    # Ambil tebakan teratas (Top Score)
    niat_tertinggi = hasil['labels'][0]
    akurasi = hasil['scores'][0] * 100
    
    print(f"\n📨 HASIL ANALISIS:")
    print(f"Teks Disensor (Aman): {pesan_aman}")
    print(f"⚠️ Kesimpulan AI: Ini mengandung unsur '{niat_tertinggi.upper()}' (Keyakinan: {akurasi:.2f}%)")
    
    # Logika status bahaya dengan THRESHOLD (Batas Minimal 50%)
    if niat_tertinggi in ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah"]:
        if akurasi >= 50.0:
            print("🚨 STATUS: RED FLAG (Kemungkinan Besar Phishing/Social Engineering!)")
        else:
            print("🟡 STATUS: KUNING (Mencurigakan, tapi keyakinan AI rendah. Cek Lapis 2/3)")
    else:
        print("✅ STATUS: AMAN (Informasi Normal)")
    print("-" * 50)

# 4. Eksekusi Analisis
print("="*50)
print("🔍 HASIL ANALISIS AI TABAYYUN")
print("="*50)

for i, pesan in enumerate(pesan_masuk):
    # Tahap A: Keamanan Dulu (Sanitasi)
    pesan_aman = sanitasi_keamanan(pesan)
    
    # Tahap B: Analisis NLP
    hasil = ai_tabayyun(pesan_aman, kategori_psikologi)
    
    # Ambil tebakan teratas (Top Score)
    niat_tertinggi = hasil['labels'][0]
    akurasi = hasil['scores'][0] * 100
    
    print(f"\n📨 PESAN KE-{i+1}:")
    print(f"Teks Asli: {pesan}")
    print(f"Teks Disensor (Aman): {pesan_aman}")
    print(f"⚠️ Kesimpulan AI: Ini mengandung unsur '{niat_tertinggi.upper()}' (Keyakinan: {akurasi:.2f}%)")
    
    # Logika status bahaya
    if niat_tertinggi in ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah"]:
        print("🚨 STATUS: RED FLAG (Kemungkinan Besar Phishing/Social Engineering!)")
    else:
        print("✅ STATUS: AMAN (Informasi Normal)")
    print("-" * 50)