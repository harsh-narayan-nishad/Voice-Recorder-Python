# Voice Recorder Feature

This module provides **call recording functionality** for NexDial.  
All incoming and outgoing calls will be recorded by the backend (Python) and can be played back or downloaded from the Next.js frontend.

---

## Features

- Automatic recording of all calls (inbound and outbound)  
- Start/Stop recording (configurable)  
- Secure storage of audio files (`.wav` / `.mp3`)  
- Playback option inside the dashboard (Next.js UI)  
- Download recordings for audit or training  
- Metadata saved (Agent ID, Campaign ID, Date/Time, Call ID)  

---

## Tech Stack

- **Backend:** Python (Flask / FastAPI) – handles recording & API  
- **Frontend:** Next.js + Shadcn UI – playback and controls  
- **Database:** PostgreSQL / SQLite – metadata of recordings  
- **Storage:** Local server storage (optionally S3 or cloud)  

---

## Project Structure

voice-recorder/
│── backend/
│ ├── main.py # Python backend entry point
│ ├── requirements.txt # Python dependencies
│ ├── routes/ # API routes for recordings
│ ├── utils/ # Audio handling utils
│ └── storage/ # Directory for audio files
│
│── frontend/
│ ├── pages/ # Next.js pages (recordings list, playback)
│ ├── components/ # UI components (player, table, filters)
│ ├── styles/ # TailwindCSS styles
│ └── utils/ # API helpers
│
└── README.md

yaml
Copy
Edit

---

## Setup Instructions

### Backend (Python)

1. Go to backend folder  
   ```bash
   cd backend
Create a virtual environment (optional but recommended)

bash
Copy
Edit
python -m venv venv
source venv/bin/activate   # for Linux/Mac
venv\Scripts\activate      # for Windows
Install dependencies

bash
Copy
Edit
pip install -r requirements.txt
Run the backend server

bash
Copy
Edit
python main.py
Backend will start at: http://localhost:5000 (configurable in code)

Frontend (Next.js)
Go to frontend folder

bash
Copy
Edit
cd frontend
Install dependencies

bash
Copy
Edit
npm install
Run the frontend dev server

bash
Copy
Edit
npm run dev
Frontend will start at: http://localhost:3000

(Optional) Build for production

bash
Copy
Edit
npm run build
npm start
