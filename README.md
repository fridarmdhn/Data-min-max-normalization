# 📊 Proyek Normalisasi Data Produk

## Mengubah Skala Data dengan Min-Max Scaling (Normalisasi Min-Max)

Repositori ini berisi implementasi sederhana teknik pra-pemrosesan data penting yang disebut **Min-Max Normalization** (Normalisasi Min-Max) menggunakan Python, Pandas, dan NumPy.

Tujuan dari proyek ini adalah untuk mengubah skala kolom data numerik yang memiliki rentang nilai sangat berbeda (misalnya, Harga jutaan vs. Rating 1-5) menjadi rentang standar antara **0 dan 1**.

---

## 💡 Mengapa Normalisasi Penting?

Normalisasi (atau *Feature Scaling*) sangat penting dalam Data Science dan Machine Learning karena:

1.  **Mencegah Dominasi Fitur:** Fitur dengan nilai yang besar (seperti Harga) dapat mendominasi perhitungan jarak, mengalahkan fitur dengan nilai kecil (seperti Rating).
2.  **Meningkatkan Kinerja Model:** Algoritma tertentu (seperti K-Nearest Neighbors dan Neural Networks) bekerja lebih baik dan lebih cepat ketika fitur-fiturnya berada pada skala yang seragam.

### Rumus Min-Max Normalization

Proses ini menskalakan setiap nilai (x) ke nilai barunya (x'):


x' = (x - min(x))/(max(x) - min(x))

min x = nilai terendah di kolom
max x = nilai tertinggi di kolom
Hasilnya adalah semua nilai dalam kolom akan berada dalam kisaran **[0, 1]**.

---

## 🛠️ Struktur Proyek

| File | Deskripsi |
| :--- | :--- |
| `data_normalization.py` | **Skrip Utama.** Kode Python yang membuat DataFrame, mendefinisikan fungsi normalisasi, dan menerapkannya. |
| `data_normalized.csv` | **Hasil Normalisasi.** File CSV yang dihasilkan yang menunjukkan data produk dalam skala [0, 1]. |

---

## ⚙️ Cara Menjalankan Skrip

### 1. Prasyarat

Pastikan Anda telah menginstal Python dan pustaka berikut:

```bash
pip install pandas numpy
