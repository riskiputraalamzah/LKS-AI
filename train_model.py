# Impor library yang dibutuhkan
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.impute import SimpleImputer
import joblib  # Library untuk menyimpan dan memuat model
import os

# --- KONFIGURASI ---
nama_file_excel = 'dataset.xlsx'  # Ganti dengan nama file Excel Anda
sheet_training = 'Training'
k = 5

print("--- Memulai Proses Pelatihan dan Penyimpanan Model ---")

# --- LANGKAH 1: Memuat Data ---
print("\nLangkah 1: Memuat data training...")
try:
    df_train = pd.read_excel(
        nama_file_excel, sheet_name=sheet_training, keep_default_na=False)
    print("Berhasil memuat data.")
except Exception as e:
    print(f"Error saat memuat data: {e}")
    exit()

# --- LANGKAH 2: Membersihkan Data dan Menangani Nilai Kosong ---
print("\nLangkah 2: Membersihkan data...")
df_train.dropna(subset=['HURUF'], inplace=True)
kolom_fitur = [f'Z{i}' for i in range(1, 17)]

imputer = SimpleImputer(strategy='mean')
df_train[kolom_fitur] = imputer.fit_transform(df_train[kolom_fitur])
print("Data telah dibersihkan dan nilai kosong diisi.")

# --- LANGKAH 3: Memisahkan Fitur dan Label ---
X_train = df_train[kolom_fitur]
y_train = df_train['HURUF']

# --- LANGKAH 4: Normalisasi Data ---
print("\nLangkah 3: Normalisasi data...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
print("Data telah dinormalisasi.")

# --- LANGKAH 5: Melatih Model KNN ---
print(f"\nLangkah 4: Melatih model KNN dengan k={k}...")
model_knn = KNeighborsClassifier(n_neighbors=k)
model_knn.fit(X_train_scaled, y_train)
print("Model berhasil dilatih.")

# --- LANGKAH 6: Menyimpan Model, Scaler, dan Imputer ---
print("\nLangkah 5: Menyimpan objek model ke file...")
joblib.dump(model_knn, 'model_knn.joblib')
joblib.dump(scaler, 'scaler.joblib')
joblib.dump(imputer, 'imputer.joblib')
print("Model, Scaler, dan Imputer telah disimpan ke file:")
print(f"- {os.path.abspath('model_knn.joblib')}")
print(f"- {os.path.abspath('scaler.joblib')}")
print(f"- {os.path.abspath('imputer.joblib')}")

print("\n--- Proses Selesai ---")
