import streamlit as st
import re
import os
import whois
import tldextract
from datetime import datetime
import socket
from transformers import pipeline
import cv2
from skimage.metrics import structural_similarity as ssim
from playwright.sync_api import sync_playwright

# ==========================================
# ⚙️ KONFIGURASI HALAMAN WEB
# ==========================================
st.set_page_config(page_title="AI Tabayyun | Anti-Phishing", page_icon="🛡️", layout="wide")

st.title("🛡️ AI Tabayyun")
st.subheader("Sistem Deteksi Intelijen Pesan Penipuan & Phishing")
st.markdown("Masukkan pesan WhatsApp / SMS yang mencurigakan di bawah ini. AI kami akan membedah niat tersembunyi dan melacak servernya!")

# ==========================================
# 🧠 CACHE MODEL AI (Biar gak loading terus)
# ==========================================
@st.cache_resource
def load_ai_model():
    return pipeline("zero-shot-classification", model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli")

ai_tabayyun = load_ai_model()

# ==========================================
# 🛠️ FUNGSI LAPIS 1: NLP
# ==========================================
def analisis_lapis_1(teks):
    kategori = ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah", "informasi resmi dan aman"]
    hasil = ai_tabayyun(teks, kategori)
    return hasil['labels'][0], hasil['scores'][0] * 100

# ==========================================
# 🛠️ FUNGSI LAPIS 3: WHOIS (Pindah ke atas biar rapi)
# ==========================================
def analisis_lapis_3(url):
    try:
        ekstrak = tldextract.extract(url)
        domain = f"{ekstrak.domain}.{ekstrak.suffix}"
        ip_server = socket.gethostbyname(domain)
        data_whois = whois.whois(domain)
        
        tgl_buat = data_whois.creation_date
        if type(tgl_buat) is list:
            tgl_buat = tgl_buat[0]
            
        if tgl_buat:
            umur_hari = (datetime.now() - tgl_buat).days
            return domain, ip_server, umur_hari
        return domain, ip_server, "Disembunyikan"
    except:
        return None, None, None

# ==========================================
# 🛠️ FUNGSI LAPIS 2: VISUAL SSIM
# ==========================================
def ambil_screenshot(url, nama_file):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=15000)
            page.screenshot(path=nama_file)
            browser.close()
            return True
    except:
        return False

def bandingkan_visual(file_tersangka, folder_db="referensi_web"):
    if not os.path.exists(folder_db) or len(os.listdir(folder_db)) == 0:
        return "Database Kosong", 0
        
    tertinggi = 0
    target = "Tidak Dikenali"
    
    img2 = cv2.imread(file_tersangka)
    for file_ref in os.listdir(folder_db):
        if file_ref.lower().endswith(('.png', '.jpg')):
            img1 = cv2.imread(os.path.join(folder_db, file_ref))
            img2_resized = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
            gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
            gray2 = cv2.cvtColor(img2_resized, cv2.COLOR_BGR2GRAY)
            
            skor, _ = ssim(gray1, gray2, full=True)
            if skor * 100 > tertinggi:
                tertinggi = skor * 100
                target = file_ref.split('.')[0]
    return target, tertinggi

# ==========================================
# 🖥️ TAMPILAN DASHBOARD (UI)
# ==========================================
pesan_masuk = st.text_area("💬 Paste Pesan / Link Mencurigakan Di Sini:", height=150)

if st.button("🔍 Analisis dengan AI Tabayyun", type="primary"):
    if not pesan_masuk.strip():
        st.warning("⚠️ Masukkan teks pesannya dulu bre!")
    else:
        with st.spinner('🤖 AI Tabayyun sedang melakukan investigasi forensik...'):
            
            # --- EKSEKUSI LAPIS 1 ---
            niat, skor_nlp = analisis_lapis_1(pesan_masuk)
            
            # Cari apakah ada link di dalam teks
            daftar_url = re.findall(r'(https?://\S+)', pesan_masuk)
            
            # TAMPILAN HASIL (Bagi jadi 3 Kolom)
            st.markdown("---")
            st.header("📊 Hasil Investigasi Forensik")
            col1, col2, col3 = st.columns(3)
            
            # TAMPILKAN LAPIS 1
            with col1:
                st.subheader("📝 Lapis 1: Psikologi Teks")
                if niat in ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah"]:
                    st.error(f"**Indikasi:** {niat.upper()}\n\n**Akurasi AI:** {skor_nlp:.2f}%")
                else:
                    st.success(f"**Indikasi:** Aman / Normal\n\n**Akurasi AI:** {skor_nlp:.2f}%")

            # JIKA ADA LINK, EKSEKUSI LAPIS 2 & 3
            if daftar_url:
                url_target = daftar_url[0] # Ambil link pertama aja
                
                # --- EKSEKUSI LAPIS 3 (Domain) ---
                domain, ip, umur = analisis_lapis_3(url_target)
                with col2:
                    st.subheader("🌍 Lapis 3: Intelijen Server")
                    if umur == "Disembunyikan" or domain == None:
                        st.warning("⚠️ Data privasi disembunyikan. Sangat mencurigakan!")
                    elif type(umur) == int and umur < 180:
                        st.error(f"**Domain:** {domain}\n\n**Umur Web:** Baru {umur} Hari!\n\n**IP:** {ip}")
                    else:
                        st.success(f"**Domain:** {domain}\n\n**Umur Web:** {umur} Hari\n\n**IP:** {ip}")
                
                # --- EKSEKUSI LAPIS 2 (Visual) ---
                with col3:
                    st.subheader("👁️ Lapis 2: Mata Visual")
                    file_ss = "temp_ss.png"
                    if ambil_screenshot(url_target, file_ss):
                        target_mirip, skor_ssim = bandingkan_visual(file_ss)
                        if skor_ssim > 80:
                            st.error(f"**Cloning Terdeteksi!**\n\nMeniru: {target_mirip.upper()}\n\n**Kemiripan:** {skor_ssim:.2f}%")
                            st.image(file_ss, caption="Tangkapan Layar Web Tersangka")
                        else:
                            st.success(f"Tampilan Unik / Aman.\n\n**Kemiripan:** {skor_ssim:.2f}%")
                            st.image(file_ss, caption="Tangkapan Layar Web Tersangka")
                    else:
                        st.warning("❌ Link mati / tidak bisa diakses AI.")
            else:
                with col2:
                    st.info("ℹ️ Tidak ada link (URL) yang terdeteksi dalam pesan.")
                with col3:
                    st.info("ℹ️ Analisis visual di-skip karena tidak ada link.")
            
            # --- KESIMPULAN AKHIR ---
            st.markdown("---")
            if niat in ["ancaman pemblokiran", "urgensi mendesak", "iming-iming hadiah"] or (daftar_url and type(umur) == int and umur < 180):
                st.error("🚨 KESIMPULAN: RED FLAG! Pesan ini kemungkinan besar adalah PENIPUAN / PHISHING. Jangan klik link atau berikan data apapun!")
            else:
                st.success("✅ KESIMPULAN: AMAN. Pesan ini terdeteksi sebagai informasi normal.")