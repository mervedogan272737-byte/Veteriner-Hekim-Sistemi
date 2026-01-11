import streamlit as st
import pandas as pd

# Sayfa Başlığı ve İkonu
st.set_page_config(page_title="Veteriner Klinik Takip", page_icon="🐾")

st.title("🐾 Veteriner Hekim Hasta Kayıt Sistemi")
st.markdown("---")

# Yan Menü (Sidebar) - Kayıt Girişi
st.sidebar.header("Yeni Hasta Kaydı")
with st.sidebar.form("hasta_formu"):
    hasta_adi = st.text_input("Hasta Adı")
    tur_irk = st.text_input("Tür / Irk")
    sahip_adi = st.text_input("Hasta Yakını (Ad Soyad)")
    telefon = st.text_input("İletişim Numarası")
    notlar = st.text_area("Kritik Tıbbi Notlar (Alerji vb.)")
    
    submit_button = st.form_submit_button(label="Kaydı Tamamla")

# Kayıt Butonuna Basıldığında Yapılacaklar
if submit_button:
    st.success(f"✅ {hasta_adi} başarıyla sisteme kaydedildi!")
    st.balloons() # Başarıyı kutlamak için küçük bir efekt!

# Arama ve Listeleme Alanı (Şimdilik Taslak)
st.subheader("📋 Kayıtlı Hastalar")
st.info("Kayıtlar burada tablo şeklinde görünecek.")