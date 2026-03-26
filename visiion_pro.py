# ==========================================
# AI TABAYYUN - LAPIS 2 (VISUAL WEB INSPECTOR PRO)
# ==========================================

import cv2
import os
import numpy as np
from skimage.metrics import structural_similarity as ssim
from playwright.sync_api import sync_playwright

def ambil_screenshot_gaib(url, nama_output="web_tersangka.png"):
    """
    Membuka link secara diam-diam (Headless) dan mengambil screenshot.
    Aman dari malware karena tidak tereksekusi di browser utama laptop.
    """
    print(f"\n🕵️‍♂️ [INTEL] AI Tabayyun menyusup ke link: {url}...")
    try:
        with sync_playwright() as p:
            # headless=True wajib biar browser nggak muncul
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            # Timeout 15 detik. Penipu kadang servernya lemot
            page.goto(url, timeout=15000) 
            page.screenshot(path=nama_output)
            browser.close()
            print("📸 [SUKSES] Screenshot web tersangka berhasil diamankan!")
            return True
    except Exception as e:
        print(f"❌ [GAGAL] Web tidak bisa diakses/mati. Error: {e}")
        return False

def hitung_kemiripan_visual(gambar_asli, gambar_tersangka):
    """
    Membandingkan 2 gambar menggunakan algoritma SSIM (Structural Similarity).
    """
    img1 = cv2.imread(gambar_asli)
    img2 = cv2.imread(gambar_tersangka)
    
    # Samakan resolusi gambar tersangka dengan gambar referensi
    img2_resized = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
    
    # Convert ke Hitam-Putih biar lebih fokus ke struktur layout (bukan warna doang)
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2_resized, cv2.COLOR_BGR2GRAY)
    
    # Hitung Skor SSIM
    skor, _ = ssim(gray1, gray2, full=True)
    persentase = skor * 100
    
    return persentase

def scan_database_referensi(file_tersangka, folder_referensi="referensi_web"):
    """
    Mengecek kecocokan wajah web tersangka dengan seluruh database web resmi.
    """
    print(f"\n🔍 [ANALISIS] Membandingkan dengan database di folder '{folder_referensi}/'...")
    
    if not os.path.exists(folder_referensi):
        print(f"⚠️ ERROR: Folder '{folder_referensi}' tidak ditemukan bre! Bikin dulu ya.")
        return None, 0

    daftar_file_referensi = os.listdir(folder_referensi)
    if len(daftar_file_referensi) == 0:
        print(f"⚠️ ERROR: Folder '{folder_referensi}' kosong! Masukin minimal 1 foto web asli.")
        return None, 0

    kemiripan_tertinggi = 0
    target_terdeteksi = "Tidak Dikenali"

    # Looping: Cek satu per satu dengan foto web asli
    for file_ref in daftar_file_referensi:
        # Cuma baca file gambar aja
        if file_ref.lower().endswith(('.png', '.jpg', '.jpeg')):
            path_ref = os.path.join(folder_referensi, file_ref)
            
            # Hitung kemiripan
            skor_mirip = hitung_kemiripan_visual(path_ref, file_tersangka)
            
            # Update skor tertinggi kalau nemu yang lebih mirip
            if skor_mirip > kemiripan_tertinggi:
                kemiripan_tertinggi = skor_mirip
                target_terdeteksi = file_ref.split('.')[0] # Ngambil nama aslinya (misal: bca_asli)

    return target_terdeteksi, kemiripan_tertinggi

# ==========================================
# 🚀 MARI KITA UJI COBA
# ==========================================
if __name__ == "__main__":
    print("="*60)
    print("🛡️ LAPIS 2: PENDETEKSI WEB CLONING (MULTI-TARGET)")
    print("="*60)
    
    # 1. Pastikan folder referensi_web udah lu bikin dan isi foto!
    folder_db = "referensi_web"
    
    # 2. Masukkan link tersangka
    # (Gw pake wikipedia aja buat tes aman. Kalau lu punya link phising beneran, sikat!)
    link_mencurigakan = input("🌐 Masukkan Link yang mau diintai (contoh: https://id.wikipedia.org): ")
    if not link_mencurigakan.startswith("http"):
        link_mencurigakan = "http://" + link_mencurigakan
        
    file_tersangka = "web_tersangka.png"
    
    # 3. Eksekusi Pengintaian
    sukses = ambil_screenshot_gaib(link_mencurigakan, file_tersangka)
    
    if sukses:
        # 4. Bandingkan dengan seluruh database referensi
        target_mirip, skor_mirip = scan_database_referensi(file_tersangka, folder_db)
        
        print(f"\n📊 HASIL ANALISIS VISUAL (LAPIS 2):")
        if skor_mirip > 80.0:
            print(f"🚨 RED FLAG: Tampilan web ini hasil CLONING / NYONTEK!")
            print(f"🎭 Target yang dipalsukan: {target_mirip.upper()}")
            print(f"📈 Tingkat Kemiripan Layout: {skor_mirip:.2f}%")
            print("⚠️ Jangan masukkan username/password/OTP apapun!")
        else:
            print(f"✅ AMAN: Layout web tidak memiliki kemiripan signifikan dengan database kita.")
            print(f"ℹ️ Paling mirip dengan {target_mirip} (Hanya {skor_mirip:.2f}%)")
            
        print("-" * 60)