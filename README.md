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
