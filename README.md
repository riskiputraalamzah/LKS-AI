# LKS JATIM 2022 - Implementasi AI

Proyek ini adalah implementasi antarmuka pengguna (GUI) untuk model prediksi AI menggunakan KNN (K-Nearest Neighbors).

## Cara Menjalankan

Ikuti langkah-langkah berikut untuk menjalankan aplikasi:

### 1. Install Dependencies

Pastikan Anda berada di dalam virtual environment. Kemudian, install semua library yang dibutuhkan dengan menjalankan perintah berikut dari terminal:

```bash
pip install -r requirements.txt
```

### 2. Latih Model

Sebelum menjalankan aplikasi, latih terlebih dahulu model machine learning dengan script yang telah disediakan:

```bash
python train_model.py
```

Perintah ini akan menghasilkan file model (`.joblib`) yang akan digunakan oleh aplikasi.

### 3. Jalankan Aplikasi GUI

Setelah model berhasil dilatih, jalankan aplikasi antarmuka pengguna (GUI) menggunakan Streamlit:

```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser Anda secara otomatis.

---

Implement Soal LKS 2022 ✅

**KNN Teknik** -> [Go to Colab](https://colab.research.google.com/drive/1pUV0-u0fX5zU20HNFAtYjxHob8V1w51m?usp=sharing)

**Result GUI (g-colab version)** -> [Go to Colab](https://colab.research.google.com/drive/1_nKrz5I5OfZa-XcfWWW1WP9W02ztI6AR?usp=sharing)
