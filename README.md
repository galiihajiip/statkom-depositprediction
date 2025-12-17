# 🏦 Naive Bayes Deposit Prediction

**EAS Statistika Komputasi 2025 - Kelompok 7**

Implementasi algoritma Naive Bayes secara manual (tanpa library sklearn) untuk klasifikasi keputusan deposito (YES/NO) menggunakan Bank Marketing Dataset.

## 👥 Anggota Kelompok

| Nama | NPM |
|------|-----|
| Galih Aji Pangestu | 24081010123 |
| Fidelia Hahas Asabela | 24081010113 |
| Bobby Surya Wijaya | 24081010058 |

## 🚀 Cara Menjalankan Aplikasi

### Prerequisites
- Python 3.8+
- pip

### Instalasi

1. Clone repository:
```bash
git clone https://github.com/galiihajiip/statkom-depositprediction.git
cd statkom-depositprediction
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Jalankan aplikasi:
```bash
streamlit run app.py
```

4. Buka browser di `http://localhost:8501`

## 📊 Fitur Aplikasi

- **Tab Training**: Menampilkan probabilitas prior dan conditional dari model Naive Bayes
- **Tab Prediksi**: Input data manual dan lihat langkah perhitungan + hasil prediksi
- **Tab Testing & Akurasi**: Evaluasi model dengan data testing dan hitung akurasi

## 🔧 Teknologi

- Python
- Streamlit
- Pandas
- Naive Bayes (Manual Implementation)

## 📝 Dataset

Bank Marketing Dataset - Prediksi apakah nasabah akan melakukan deposit atau tidak berdasarkan:
- Age (Umur)
- Job (Pekerjaan)
- Housing (Kepemilikan Rumah)
- Poutcome (Hasil Kampanye Sebelumnya)
