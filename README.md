# Navya Dairy — milk collection management app

A simple, mobile-friendly web app to record daily milk collection from
farmers, view all records, and see farmer-wise totals. Built with
Flask (Python) + SQLite.

## Features
- Dashboard with today's collection summary
- Add milk collection entries (farmer, date, shift, quantity, fat %, rate)
- Amount is calculated automatically (quantity x rate)
- View / delete all entries
- Farmer-wise report (total liters, average fat %, total amount)
- Responsive design — works on both desktop and mobile browsers

## Setup

1. Make sure Python 3.9+ is installed.
2. Open a terminal in this folder and install dependencies:

   ```
   pip install -r requirements.txt
   ```

3. Run the app:

   ```
   python app.py
   ```

4. Open your browser to:

   ```
   http://127.0.0.1:5000
   ```

   The database file (`navya_dairy.db`) is created automatically on
   first run in the same folder.

## Using it from your phone (same wifi)

1. Find your computer's local IP address (e.g. `192.168.1.5`).
2. Run the app as above — it already listens on `0.0.0.0`, so it's
   reachable on your network.
3. On your phone's browser (same wifi), open:
   `http://<your-computer-ip>:5000`

## Project structure

```
navya_dairy/
├── app.py               # Flask app: routes and database logic
├── requirements.txt
├── templates/            # HTML pages (Jinja2 templates)
│   ├── base.html          # shared layout + navigation
│   ├── index.html         # dashboard
│   ├── add_entry.html     # add entry form
│   ├── entries.html       # all entries list
│   └── reports.html       # farmer-wise summary
└── static/
    └── style.css          # all styling
```

## Ideas for next features
- Login for the dairy owner (so it's private)
- Edit an existing entry (currently only add/delete)
- Export reports as PDF or Excel
- Filter entries by farmer or date range
- SMS/WhatsApp reminder for daily collection
- Deploy online (e.g. Render, PythonAnywhere) so it's accessible
  from anywhere, not just your wifi
