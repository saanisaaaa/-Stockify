# DOKUMEN PENGUMPULAN VIDEO TUTORIAL KOMPREHENSIF

## Identitas Mahasiswa

- **Nama:** Annisa Nurjannah
- **NIM:** 2371020056
- **Kelas:** 7A

## Tautan Pengumpulan

**1. Repositori GitHub**

[https://github.com/saanisaaaa/-Stockify](https://github.com/saanisaaaa/-Stockify)

**2. Video Tutorial Google Drive**

[https://drive.google.com/drive/folders/1f5sMFNRdpISVYWnCaxnic8Znx_9temAl](https://drive.google.com/drive/folders/1f5sMFNRdpISVYWnCaxnic8Znx_9temAl)

# Stockify – Sistem Informasi Manajemen Stok Barang

Stockify merupakan aplikasi berbasis web yang dikembangkan untuk membantu pengelolaan data produk dan stok barang secara lebih terstruktur. Aplikasi ini dibangun menggunakan Django dan menyediakan fitur pengelolaan produk serta REST API untuk mengakses data produk.

## Fitur yang Tersedia

- Menampilkan daftar produk.
- Menambahkan data produk.
- Mengubah data produk.
- Menghapus data produk.
- Menyimpan informasi kode produk, nama produk, kategori, harga, dan stok.
- Menyediakan REST API untuk mengakses dan mengelola data produk.
- Menjalankan aplikasi menggunakan Docker.

## Teknologi yang Digunakan

- Python 3.11
- Django 5.2
- Django REST Framework
- SQLite
- HTML dan CSS
- Docker
- Git dan GitHub

## Struktur Data Produk

Data produk memiliki beberapa atribut berikut:

| Atribut | Keterangan |
|---|---|
| kode_produk | Kode unik produk |
| nama_produk | Nama produk |
| kategori | Kategori produk |
| harga | Harga produk |
| stok | Jumlah stok produk |
| tanggal_ditambahkan | Waktu data produk ditambahkan |

## Instalasi dan Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/saanisaaaa/-Stockify.git
cd -Stockify
```

### 2. Membuat Virtual Environment

```bash
python -m venv venv
```

Aktifkan virtual environment:

Windows:
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Migrasi Database

```bash
python manage.py migrate
```

### 5. Jalankan Server

```bash
python manage.py runserver
```

Buka aplikasi melalui browser:

`http://127.0.0.1:8000/products/`

## Menjalankan dengan Docker

Pastikan Docker Desktop sudah aktif.

### 1. Build Docker Image

```bash
docker build -t stockify .
```

### 2. Jalankan Container

```bash
docker run -d -p 8000:8000 --name stockify-container stockify
```

### 3. Akses Aplikasi

Buka browser:

`http://localhost:8000/products/`

### 4. Menghentikan Container

```bash
docker stop stockify-container
```

Untuk menghapus container:

```bash
docker rm stockify-container
```

## REST API

Stockify menyediakan REST API untuk pengelolaan data produk.

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/products/` | Menampilkan seluruh produk |
| POST | `/api/products/` | Menambahkan produk |
| GET | `/api/products/{id}/` | Menampilkan detail produk |
| PUT | `/api/products/{id}/` | Memperbarui seluruh data produk |
| PATCH | `/api/products/{id}/` | Memperbarui sebagian data produk |
| DELETE | `/api/products/{id}/` | Menghapus produk |

Contoh akses API:

`http://127.0.0.1:8000/api/products/`

## Pengembang

**Stockify**  
Dikembangkan sebagai proyek aplikasi sistem informasi manajemen stok barang.

GitHub Repository:  
https://github.com/saanisaaaa/-Stockify
