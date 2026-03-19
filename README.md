# ⚙️ Asynchronous Job Processing System

A backend system that processes tasks asynchronously using a queue-based worker architecture, with a web-based dashboard for real-time job tracking.

---

## 🚀 Features

- Asynchronous job execution using background worker threads  
- Queue-based task processing system  
- Real-time job status tracking (Queued → Processing → Completed)  
- Persistent storage using JSON (`jobs.json`)  
- Interactive UI built with Tailwind CSS  
- Job history dashboard  

---

## 🧠 Architecture

Client (Browser UI) → Flask API → Task Queue → Worker Thread → Result Storage

---

## 🛠 Tech Stack

- Backend: Flask (Python)  
- Concurrency: Threading + Queue  
- Frontend: HTML, JavaScript, Tailwind CSS  
- Storage: JSON (simulating database)  

---

## 📸 Demo

- Enter task (e.g. "Generate report", "Scrape website data")  
- Submit job  
- Track real-time status updates  
- View job history  

---

## ▶️ How to Run

```bash
pip install flask
python app.py
