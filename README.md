# CRUD API dengan Django REST Framework

Project ini adalah contoh sederhana API CRUD untuk mengelola data employee dan department menggunakan Django dan Django REST Framework.

## Fitur

- Membuat, membaca, memperbarui, dan menghapus data employee
- Membuat, membaca, memperbarui, dan menghapus data department
- Mendukung upload file sederhana
- Menggunakan PostgreSQL sebagai database default
- Dilengkapi dengan CORS support

## Teknologi yang Digunakan

- Python
- Django
- Django REST Framework
- PostgreSQL
- django-cors-headers

## Struktur Project

```text
Crud_Api/
├── Crud_Api/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── Crud_Employee/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── manage.py
└── README.md
```

## Prasyarat

Pastikan perangkat Anda sudah menginstall:

- Python 3.9+
- PostgreSQL
- pip

## Instalasi

1. Masuk ke folder project

```bash
cd e:\master project\belajarpython\Crud_Api
```

2. Buat virtual environment (disarankan)

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependency

```bash
pip install django djangorestframework psycopg2-binary django-cors-headers
```

## Konfigurasi Database

Project ini saat ini dikonfigurasi menggunakan PostgreSQL di file `Crud_Api/settings.py`.

Pastikan database PostgreSQL sudah tersedia, lalu sesuaikan konfigurasi jika diperlukan:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'postgres',
        'USER': 'postgres',
        'PASSWORD': 'root',
        'HOST': 'localhost',
        'PORT': '5432'
    }
}
```

Jika Anda ingin menggunakan database lain, ubah konfigurasi tersebut sesuai kebutuhan.

## Migrasi Database

Jalankan perintah berikut:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Menjalankan Server

```bash
python manage.py runserver
```

Server akan berjalan di:

```text
http://127.0.0.1:8000/
```

## Endpoint API

Project ini menyediakan endpoint CRUD berikut:

### Employee

- `GET /employee/` -> mengambil semua data employee
- `POST /employee/` -> menambah employee
- `PUT /employee/` -> mengupdate employee
- `DELETE /employee/` -> menghapus employee

### Department

- `GET /department/` -> mengambil semua data department
- `POST /department/` -> menambah department
- `PUT /department/` -> mengupdate department
- `DELETE /department/` -> menghapus department

### Upload File

- `POST /savefile/` -> mengupload file

## Contoh Request

### Menambah Employee

```bash
curl -X POST http://127.0.0.1:8000/employee/ \
  -H "Content-Type: application/json" \
  -d '{
    "EmployeeName": "John Doe",
    "Department": "IT",
    "DateOfJoining": "2024-01-01",
    "PhotoFileName": "john.png"
  }'
```

### Menambah Department

```bash
curl -X POST http://127.0.0.1:8000/department/ \
  -H "Content-Type: application/json" \
  -d '{
    "DepartmentName": "Engineering"
  }'
```

## Catatan

- Project ini masih bersifat sederhana dan cocok untuk belajar dasar API CRUD dengan Django.
- Untuk deployment ke environment production, sebaiknya ubah `SECRET_KEY`, aktifkan `DEBUG=False`, dan gunakan konfigurasi database yang aman.

## Kontribusi

Jika Anda ingin mengembangkan project ini lebih lanjut, silakan lakukan fork dan submit pull request.
