# ==========================================
# AI TABAYYUN - LAPIS 3 (INTELIJEN DOMAIN & SERVER)
# ==========================================

import whois
import tldextract
from datetime import datetime
import socket

def ekstrak_domain_utama(url):
    """Mengambil nama domain inti (misal dari https://wa.me.bca-promo.com -> bca-promo.com)"""
    ekstrak = tldextract.extract(url)
    domain_utama = f"{ekstrak.domain}.{ekstrak.suffix}"
    return domain_utama

def lacak_ip_server(domain):
    """Melacak IP Address dari server web tersebut"""
    try:
        ip = socket.gethostbyname(domain)
        return ip
    except:
        return "IP Disembunyikan / Tidak Ditemukan"

def investigasi_domain(url):
    print(f"\n🕵️‍♂️ [INTEL] Menyelidiki rekam jejak KTP Website: {url}...")
    
    domain = ekstrak_domain_utama(url)
    if not domain or domain == ".":
        print("❌ URL tidak valid atau tidak memiliki domain standar.")
        return None

    ip_server = lacak_ip_server(domain)
    print(f"🌍 Memeriksa server dengan IP: {ip_server}")

    try:
        # Melakukan proses WHOIS (Ngecek KTP Domain ke database global)
        data_whois = whois.whois(domain)
        
        # Mengambil tanggal pembuatan (Creation Date)
        tgl_buat = data_whois.creation_date
        
        # WHOIS kadang ngasih list tanggal, kita ambil yang pertama aja
        if type(tgl_buat) is list:
            tgl_buat = tgl_buat[0]
            
        if tgl_buat:
            # Hitung umur domain
            sekarang = datetime.now()
            umur_hari = (sekarang - tgl_buat).days
            
            # Mengambil info perusahaan penyewa server (Registrar)
            registrar = data_whois.registrar or "Tidak Diketahui"
            
            print("\n📋 LAPORAN FORENSIK SERVER:")
            print(f"Nama Domain   : {domain}")
            print(f"IP Address    : {ip_server}")
            print(f"Perusahaan    : {registrar}")
            print(f"Tanggal Buat  : {tgl_buat.strftime('%Y-%m-%d')}")
            print(f"Umur Website  : {umur_hari} hari")
            
            # LOGIKA STATUS BAHAYA
            # Jika umur domain di bawah 180 hari (6 bulan), patut dicurigai!
            if umur_hari < 180:
                print(f"🚨 RED FLAG (LAPIS 3): Domain baru dibuat {umur_hari} hari yang lalu!")
                print("⚠️ Web resmi instansi/bank umurnya pasti sudah bertahun-tahun.")
                return "BAHAYA"
            else:
                print("✅ AMAN: Umur domain sudah tua dan terpercaya.")
                return "AMAN"
        else:
            print("🟡 STATUS KUNING: Data pembuatan domain disembunyikan oleh pemilik (Privasi Ketat).")
            return "MENCURIGAKAN"
            
    except Exception as e:
        print("🟡 STATUS KUNING: Domain menggunakan ekstensi negara khusus (.id, .go.id) atau server mati/diblokir.")
        return "MENCURIGAKAN"

# ==========================================
# 🚀 MARI KITA UJI COBA LAPIS 3
# ==========================================
if __name__ == "__main__":
    print("="*60)
    print("🛡️ LAPIS 3: PELACAK UMUR WEBSITE (ANTI WEB BARU/SEMENTARA)")
    print("="*60)
    
    # Tes pakai web resmi (BCA) dan web yang lu curigai
    link_tes = input("🌐 Masukkan Link yang mau dilacak (contoh: https://www.klikbca.com): ")
    
    if not link_tes.startswith("http"):
        link_tes = "http://" + link_tes
        
    hasil = investigasi_domain(link_tes)
    print("-" * 60)