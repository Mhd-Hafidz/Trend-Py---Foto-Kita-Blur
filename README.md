# ✌️ Peace Gesture Blur Camera

Aplikasi Python sederhana yang menggunakan **OpenCV** dan **MediaPipe** untuk mendeteksi gesture tangan **Peace (✌️)** melalui kamera laptop. Ketika gesture peace terdeteksi, tampilan kamera akan otomatis menjadi blur secara real-time.

## 📸 Preview

**Normal Camera**
- Kamera menampilkan gambar seperti biasa.

**Peace Gesture (✌️)**
- Kamera otomatis berubah menjadi blur.

---

## ✨ Fitur

- 📷 Menggunakan kamera laptop secara real-time.
- ✌️ Deteksi gesture tangan Peace.
- 🌫️ Efek Gaussian Blur otomatis.
- ⚡ Deteksi cepat menggunakan MediaPipe Hands.
- 💻 Ringan dan mudah dijalankan.

---

## 🛠️ Teknologi

- Python 3.12
- OpenCV
- MediaPipe
- NumPy

---

## 📦 Instalasi

Clone repository:

```bash
git clone https://github.com/username/peace-gesture-blur.git
```

Masuk ke folder project:

```bash
cd peace-gesture-blur
```

Install dependency:

```bash
pip install opencv-python mediapipe==0.10.14 numpy
```

---

## ▶️ Menjalankan Program

```bash
python index.py
```

atau

```bash
py -3.12 index.py
```

---

## 🎮 Cara Menggunakan

1. Jalankan program.
2. Izinkan kamera aktif.
3. Arahkan tangan ke kamera.
4. Bentuk gesture **Peace (✌️)**.
5. Kamera akan berubah menjadi blur.
6. Lepaskan gesture untuk mengembalikan tampilan normal.

---

## ⌨️ Kontrol

| Tombol | Fungsi |
|---------|--------|
| ESC | Keluar dari aplikasi |
| Q | Keluar dari aplikasi |

---

## 📁 Struktur Project

```
Peace-Blur/
│
├── index.py
├── README.md
└── requirements.txt
```

---

## 📋 Requirements

```
opencv-python
mediapipe==0.10.14
numpy
```

---

## 📄 requirements.txt

```txt
opencv-python
mediapipe==0.10.14
numpy
```

Install dengan:

```bash
pip install -r requirements.txt
```

---

## 💡 Cara Kerja

1. Kamera menangkap video secara real-time.
2. MediaPipe mendeteksi posisi landmark tangan.
3. Program mengenali gesture **Peace (✌️)**.
4. Jika gesture terdeteksi, frame diberi efek **Gaussian Blur**.
5. Jika gesture tidak terdeteksi, tampilan kembali normal.

---

## 🚀 Pengembangan Selanjutnya

- Background blur saja.
- Face tracking.
- Gesture tambahan.
- Efek transisi blur yang halus.
- Zoom effect.
- Glow animation.
- Screenshot otomatis.
- Rekam video.

---

## 👨‍💻 Author

**Mhd. Hafidz Sya'bani**

Frontend Developer | Informatics Student

---

## ⭐ License

Project ini dibuat untuk tujuan pembelajaran dan pengembangan portofolio.
