import pandas as pd
import numpy as np
# Rani
# Membuat DataFrame berdasarkan tabel data produk 
data = {
    "ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Nama Produk": ["Sepatu Sneakers", "Blender Elektrik", "T-Shirt Pria", "Meja Belajar Kayu", "Laptop Gaming",
                    "Handphone Android", "Kompor Gas 2 Tungku", "Buku Motivasi", "Tas Punggung", "Rice"],
    "Kategori": ["Fashion", "Elektronik", "Fashion", "Furniture", "Elektronik", "Elektronik", "Rumah Tangga", "Buku", "Fashion", "Elektronik"],
    "Harga (Rp)": [300000, 500000, np.nan, 800000, 12000000, np.nan, 400000, 90000, 200000, 350000],
    "Rating": [4.8, 4.5, 4.1, 4.9, 4.7, np.nan, 3.9, 4.2, 4.6, 3.7],
    "Jumlah Ulasan": [120, 80, 45, 200, np.nan, 100, 60, np.nan, 95, 70],
    "Stok": [50, np.nan, 100, 10, 5, 20, 70, np.nan, 80, 40],
    "Jumlah Terjual": [500, 200, 80, 700, 300, 250, np.nan, 110, 180, np.nan]
}

df = pd.DataFrame(data)

# Fungsi untuk melakukan Min-Max Normalization
def min_max_normalize(column):
    """
    Melakukan normalisasi Min-Max pada kolom.
    (Value - Min) / (Max - Min)
    """
    return (column - column.min()) / (column.max() - column.min())

# Menerapkan normalisasi pada kolom numerik
df_normalized = df.copy()
numerical_columns = ["Harga (Rp)", "Rating", "Jumlah Ulasan", "Stok", "Jumlah Terjual"]

for column in numerical_columns:
    df_normalized[column] = min_max_normalize(df[column])

# Menampilkan hasil
print("--- DataFrame Asli ---")
print(df)
print("\n--- DataFrame Setelah Min-Max Normalization ---")
print(df_normalized)

# Menyimpan hasil ke file CSV
df_normalized.to_csv("data_normalized.csv", index=False)
print("\nHasil normalisasi disimpan ke data_normalized.csv")