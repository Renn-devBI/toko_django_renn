# Project Toko - Django

## Struktur Folder
```
toko/
│  manage.py
│  db.sqlite3
│  README.md
│
├── toko/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── produk/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   │   └── 0001_initial.py
│   └── templates/
│       └── produk/
│           ├── index.html
│           ├── form.html
│           └── hapus.html
│
└── templates/
    ├── base.html
    └── registration/
        └── login.html
```

## URL Routes
| URL | Keterangan |
|-----|-----------|
| `/` | Redirect ke daftar produk |
| `/login/` | Halaman login |
| `/logout/` | Logout |
| `/produk/` | Daftar semua produk |
| `/produk/tambah/` | Tambah produk baru |
| `/produk/edit/<id>/` | Edit produk |
| `/produk/hapus/<id>/` | Hapus produk |
| `/admin/` | Django Admin Panel |

## Login
- **Username:** Shirochan1
- **Password:** Shirochan1

## Cara Menjalankan
```bash
# 1. Install dependencies
pip install django

# 2. Masuk folder project
cd toko

# 3. Migrate database (sudah include db.sqlite3)
python manage.py migrate

# 4. Jalankan server
python manage.py runserver

# 5. Buka browser
# http://127.0.0.1:8000/
```

## Database Model: Produk
| Field | Tipe | Keterangan |
|-------|------|-----------|
| id | AutoField | Primary key otomatis |
| nama | CharField(200) | Nama produk |
| harga | DecimalField | Harga produk (Rp) |
| stok | IntegerField | Jumlah stok |
