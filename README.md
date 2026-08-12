Bisa. Karena ini **README untuk temanmu yang akan mengambil/menjalankan project `kuma-adapter`**, saya sarankan README-nya menjelaskan 4 hal utama:

1. Project ini sebenarnya untuk apa.
2. Arsitektur dan hubungan dengan Laravel + Uptime Kuma.
3. Cara menjalankan dari awal tanpa Docker.
4. Cara push/update project ke Git.

Berikut README yang bisa langsung kamu simpan sebagai `README.md` di `kuma-adapter`.

````markdown
# Kuma Adapter

Adapter service untuk menghubungkan aplikasi Monitoring Laravel dengan Uptime Kuma.

Project ini dibuat menggunakan **Python + FastAPI** dan berfungsi sebagai perantara antara:

- Frontend Monitoring
- Backend Laravel
- Uptime Kuma

Adapter menyediakan API sederhana untuk membuat monitor, mengambil daftar monitor, mengambil status monitor, dan melakukan pengecekan URL.

---

## 1. Arsitektur

Alur sistem:

```text
                    ┌─────────────────────┐
                    │      Frontend       │
                    │  Monitoring System  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Laravel Backend   │
                    │     be_aptika       │
                    └──────────┬──────────┘
                               │
                               │ HTTP
                               ▼
                    ┌─────────────────────┐
                    │    Kuma Adapter     │
                    │     FastAPI         │
                    │    Port: 8001       │
                    └──────────┬──────────┘
                               │
                               │ Socket.IO
                               ▼
                    ┌─────────────────────┐
                    │    Uptime Kuma      │
                    │     Port: 3001      │
                    └─────────────────────┘
````

### Fungsi masing-masing

#### Frontend

Menampilkan:

* daftar aplikasi yang dimonitor
* status ONLINE
* status OFFLINE
* status WARNING
* status KUMA_MISSING
* status aktif/nonaktif

#### Laravel Backend

Bertanggung jawab terhadap:

* penyimpanan data aplikasi monitoring
* relasi aplikasi dengan Uptime Kuma
* sinkronisasi status
* API untuk frontend

#### Kuma Adapter

Bertanggung jawab terhadap:

* koneksi ke Uptime Kuma
* login ke Uptime Kuma
* membuat monitor
* mengambil daftar monitor
* mengambil status monitor
* mengubah status Uptime Kuma menjadi status yang mudah digunakan Laravel

#### Uptime Kuma

Bertanggung jawab terhadap:

* monitoring URL
* pengecekan availability
* pencatatan status monitor
* monitoring interval

---

# 2. Teknologi

* Python 3.10+
* FastAPI
* Uvicorn
* uptime-kuma-api
* Requests
* python-dotenv
* Uptime Kuma 2.x

Versi `uptime-kuma-api` yang digunakan:

```text
1.2.1
```

---

# 3. Struktur Project

Contoh struktur:

```text
kuma-adapter/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── schemas.py
│   │
│   └── kuma/
│       └── kuma_service.py
│
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

> Nama file/folder dapat berbeda tergantung versi project.

---

# 4. Requirements

Pastikan sudah terinstall:

```text
Python 3.10+
Git
Uptime Kuma
```

Project ini tidak membutuhkan Docker untuk development.

---

# 5. Clone Project

Clone repository:

```bash
git clone https://github.com/DzikriAli/kuma-adapter.git
```

Masuk ke project:

```bash
cd kuma-adapter
```

Checkout branch development:

```bash
git checkout fix/monitoring-uptime-kuma
```

---

# 6. Membuat Virtual Environment

Windows:

```powershell
python -m venv venv
```

Aktifkan:

```powershell
.\venv\Scripts\Activate.ps1
```

Jika menggunakan Command Prompt:

```cmd
venv\Scripts\activate
```

Jika berhasil akan terlihat:

```text
(venv)
```

di awal terminal.

---

# 7. Install Dependencies

Install dependency:

```powershell
pip install -r requirements.txt
```

Dependency utama:

```text
fastapi
uvicorn
python-dotenv
requests
uptime-kuma-api
```

Cek package:

```powershell
pip show uptime-kuma-api
```

Versi yang digunakan:

```text
Version: 1.2.1
```

---

# 8. Environment Configuration

Buat file:

```text
.env
```

Contoh:

```env
KUMA_URL=http://127.0.0.1:3001
KUMA_USERNAME=zikuri
KUMA_PASSWORD=password_uptime_kuma
```

Sesuaikan:

```text
KUMA_URL
KUMA_USERNAME
KUMA_PASSWORD
```

dengan Uptime Kuma yang digunakan.

## Jangan commit `.env`

`.env` berisi credential.

Pastikan `.gitignore` memiliki:

```gitignore
venv/
__pycache__/
*.pyc
.env
```

Untuk dibagikan ke tim, gunakan:

```text
.env.example
```

Contoh:

```env
KUMA_URL=http://127.0.0.1:3001
KUMA_USERNAME=
KUMA_PASSWORD=
```

---

# 9. Menjalankan Uptime Kuma

Uptime Kuma harus berjalan terlebih dahulu.

Default development:

```text
http://127.0.0.1:3001
```

Pastikan halaman login Uptime Kuma dapat dibuka.

Jika:

```text
http://127.0.0.1:3001
```

tidak dapat dibuka, Kuma Adapter tidak akan dapat membuat atau mengambil monitor.

---

# 10. Menjalankan Kuma Adapter

Pastikan virtual environment aktif:

```powershell
.\venv\Scripts\Activate.ps1
```

Jalankan:

```powershell
python -m uvicorn app.main:app --reload --port 8001
```

Jika berhasil:

```text
Uvicorn running on http://127.0.0.1:8001
```

API Adapter berjalan di:

```text
http://127.0.0.1:8001
```

Swagger:

```text
http://127.0.0.1:8001/docs
```

---

# 11. Mengecek Health

Buka:

```text
GET /health
```

Contoh:

```bash
curl http://127.0.0.1:8001/health
```

Response:

```json
{
  "status": "ok"
}
```

---

# 12. API Endpoint

## GET /monitors

Mengambil semua monitor dari Uptime Kuma.

```text
GET http://127.0.0.1:8001/monitors
```

Contoh:

```bash
curl http://127.0.0.1:8001/monitors
```

Response berisi daftar monitor dari Uptime Kuma.

---

## GET /monitors/{monitor_id}/status

Mengambil status monitor tertentu.

Contoh:

```text
GET /monitors/3/status
```

Response:

```json
{
  "monitor_id": 3,
  "status": "OFFLINE"
}
```

Status yang digunakan Adapter:

```text
ONLINE
OFFLINE
PENDING
UNKNOWN
```

Status `PENDING` kemudian dapat dipetakan oleh Laravel menjadi:

```text
WARNING
```

---

## POST /monitors

Membuat monitor baru di Uptime Kuma.

Request:

```json
{
  "name": "Test Adapter",
  "url": "https://www.google.com"
}
```

Contoh:

```bash
curl -X POST \
  http://127.0.0.1:8001/monitors \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Test Adapter\",\"url\":\"https://www.google.com\"}"
```

Response:

```json
{
  "msg": "successAdded",
  "msgi18n": true,
  "monitorID": 1
}
```

`monitorID` kemudian disimpan oleh Laravel sebagai:

```text
kuma_monitor_id
```

---

## POST /check

Melakukan pengecekan URL menggunakan HTTP request dan retry.

Request:

```json
{
  "url": "https://www.google.com",
  "retry_count": 2,
  "timeout": 3000
}
```

Status yang dapat dihasilkan:

```text
ONLINE
WARNING
OFFLINE
```

### ONLINE

Request berhasil tanpa retry.

### WARNING

Request awal gagal tetapi berhasil pada retry berikutnya.

### OFFLINE

Semua percobaan gagal.

---

# 13. Konsep Status Monitoring

Sistem menggunakan beberapa status.

## ONLINE

Monitor masih ada di Uptime Kuma dan statusnya UP.

```text
Uptime Kuma → UP
Laravel → ONLINE
is_active → true
```

## OFFLINE

Monitor masih ada di Uptime Kuma tetapi statusnya DOWN.

```text
Uptime Kuma → DOWN
Laravel → OFFLINE
is_active → true
```

## WARNING

Monitor masih ada tetapi statusnya belum stabil/pending.

```text
Uptime Kuma → PENDING
Laravel → WARNING
is_active → true
```

## KUMA_MISSING

Monitor sudah tidak ditemukan di Uptime Kuma.

```text
Uptime Kuma → monitor tidak ditemukan
Laravel → KUMA_MISSING
is_active → false
```

Contoh:

```text
Test Offline
Kuma ID: #3
Status: KUMA_MISSING
Aktif: false
```

---

# 14. Sinkronisasi dengan Laravel

Laravel menjalankan proses:

```text
Laravel
   │
   ▼
GET /monitors
   │
   ▼
Ambil semua ID monitor dari Kuma
   │
   ▼
Bandingkan dengan kuma_monitor_id
   │
   ├── ID ditemukan
   │       │
   │       ▼
   │   GET /monitors/{id}/status
   │       │
   │       ▼
   │   ONLINE / OFFLINE / WARNING
   │
   └── ID tidak ditemukan
           │
           ▼
       KUMA_MISSING
       is_active = false
```

Contoh:

```text
Database:
kuma_monitor_id = 7

Kuma:
[4, 5, 6, 7, 8]

→ ditemukan
→ cek status
```

Jika:

```text
Database:
kuma_monitor_id = 7

Kuma:
[4, 5, 6, 8]

→ tidak ditemukan
→ KUMA_MISSING
→ is_active = false
```

---

# 15. Menjalankan Backend Laravel

Kuma Adapter harus berjalan sebelum Laravel melakukan request.

Jalankan:

```powershell
php artisan serve
```

Contoh:

```text
http://127.0.0.1:8000
```

Environment Laravel harus mengarah ke Adapter:

```env
KUMA_ADAPTER_URL=http://127.0.0.1:8001
```

---

# 16. Urutan Menjalankan Semua Project

Untuk development tanpa Docker, jalankan dalam beberapa terminal.

### Terminal 1 — Uptime Kuma

```text
Uptime Kuma
Port 3001
```

Pastikan:

```text
http://127.0.0.1:3001
```

bisa dibuka.

### Terminal 2 — Kuma Adapter

```powershell
cd C:\Magang\aptika\kuma-adapter
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload --port 8001
```

### Terminal 3 — Laravel Backend

```powershell
cd C:\Magang\aptika\be_aptika
php artisan serve
```

### Terminal 4 — Frontend

Masuk ke project frontend dan jalankan sesuai konfigurasi project:

```powershell
npm install
npm run dev
```

---

# 17. Troubleshooting

## Error: Connection refused port 3001

Contoh:

```text
Failed to connect to 127.0.0.1 port 3001
```

Artinya Uptime Kuma belum berjalan.

Cek:

```text
http://127.0.0.1:3001
```

---

## Error: Connection refused port 8001

Contoh:

```text
Failed to connect to 127.0.0.1 port 8001
```

Artinya Kuma Adapter belum berjalan.

Jalankan:

```powershell
python -m uvicorn app.main:app --reload --port 8001
```

---

## Error: 500 saat POST /monitors

Pertama cek terminal Kuma Adapter.

Biasanya penyebabnya:

* Uptime Kuma tidak berjalan
* credential salah
* `KUMA_URL` salah
* monitor data tidak sesuai versi Uptime Kuma

Pastikan:

```env
KUMA_URL=http://127.0.0.1:3001
```

---

## Error `unable to connect`

Contoh:

```text
uptime_kuma_api.exceptions.UptimeKumaException:
unable to connect
```

Pastikan:

```text
Uptime Kuma hidup
        ↓
Port 3001 aktif
        ↓
KUMA_URL benar
        ↓
Username benar
        ↓
Password benar
```

---

## Monitor OFFLINE tetapi dashboard ONLINE

Jalankan:

```text
GET /monitors/{monitor_id}/status
```

Contoh:

```text
GET /monitors/3/status
```

Response yang benar:

```json
{
  "monitor_id": 3,
  "status": "OFFLINE"
}
```

Jika Adapter sudah mengembalikan `OFFLINE`, masalah berada di proses sinkronisasi Laravel.

---

## Monitor sudah dihapus di Kuma tetapi masih muncul

Jalankan sinkronisasi Laravel:

```powershell
php artisan monitoring:sync
```

Jika monitor sudah tidak ada di Kuma, Laravel akan mengubah:

```text
status = KUMA_MISSING
is_active = false
```

---

# 18. Git Workflow

Branch utama fitur monitoring:

```text
fix/monitoring-uptime-kuma
```

Untuk mengambil branch:

```powershell
git fetch origin
git switch fix/monitoring-uptime-kuma
git pull origin fix/monitoring-uptime-kuma
```

Setelah melakukan perubahan:

```powershell
git status
```

Tambahkan:

```powershell
git add .
```

Commit:

```powershell
git commit -m "fix: update monitoring adapter"
```

Push:

```powershell
git push
```

---

# 19. Jangan Push File Sensitif

Jangan pernah commit:

```text
.env
venv/
__pycache__/
*.pyc
```

`.env` dapat berisi:

```text
KUMA_USERNAME
KUMA_PASSWORD
```

Jika membutuhkan konfigurasi untuk anggota tim, gunakan:

```text
.env.example
```

Contoh:

```env
KUMA_URL=http://127.0.0.1:3001
KUMA_USERNAME=
KUMA_PASSWORD=
```

---

# 20. Quick Start

Jika semua requirement sudah tersedia:

```powershell
git clone https://github.com/DzikriAli/kuma-adapter.git
cd kuma-adapter

git switch fix/monitoring-uptime-kuma

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Buat `.env`:

```env
KUMA_URL=http://127.0.0.1:3001
KUMA_USERNAME=USERNAME_KUMA
KUMA_PASSWORD=PASSWORD_KUMA
```

Pastikan Uptime Kuma berjalan di:

```text
http://127.0.0.1:3001
```

Kemudian jalankan:

```powershell
python -m uvicorn app.main:app --reload --port 8001
```

Buka:

```text
http://127.0.0.1:8001/docs
```

Jika Swagger muncul, Kuma Adapter sudah berjalan.

---

# 21. Development Notes

Project ini dikembangkan untuk kebutuhan sistem monitoring aplikasi.

Kuma Adapter dibuat agar Laravel tidak perlu berkomunikasi langsung dengan API internal Uptime Kuma.

Dengan adanya Adapter:

```text
Laravel
   ↓
REST API
   ↓
Kuma Adapter
   ↓
Uptime Kuma
```

Laravel hanya perlu mengetahui endpoint Adapter seperti:

```text
GET  /monitors
GET  /monitors/{id}/status
POST /monitors
POST /check
```

Hal ini juga memudahkan pengembangan karena perubahan komunikasi dengan Uptime Kuma dapat ditangani di Adapter tanpa mengubah banyak kode Laravel.

````

### Ada satu koreksi kecil sebelum kamu commit README

Karena sebelumnya kita sudah memastikan **`uptime-kuma-api` versi 1.2.1**, bagian itu sudah saya sesuaikan.

Dan untuk temanmu, saya sangat menyarankan README ini menjelaskan bahwa **Uptime Kuma bukan bagian dari repo `kuma-adapter`**. Mereka harus menjalankan tiga komponen secara terpisah:

```text
Uptime Kuma       → 3001
Kuma Adapter      → 8001
Laravel Backend   → 8000
````

Jadi temanmu tidak bingung mengira harus memasukkan source Uptime Kuma ke repository adapter.

Kalau mau langsung dibuatkan file `README.md` yang siap kamu masukkan ke repo, saya juga bisa buatkan file-nya.
