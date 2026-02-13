# 🎵 Mashup Generator Web Application

**Roll Number:** 102303670  
**Course Assignment:** Mashup Generator System  

This project automatically creates a **song mashup** by downloading multiple videos from YouTube, converting them into audio, trimming each clip, merging them into one file, and optionally sending the final mashup via email through a web interface.

---

# 🚀 Features

✅ Download N videos of a singer from YouTube  
✅ Convert videos to audio  
✅ Trim first Y seconds of each audio  
✅ Merge all audio into a single mashup  
✅ Command Line Interface  
✅ Flask Web Application  
✅ Email delivery (ZIP file)  

---

# 🛠 Technologies Used

- Python 3
- Flask
- yt-dlp
- MoviePy (v1.0.3)
- pydub
- yagmail
- FFmpeg

---

# 📂 Project Structure

MashupProject
│
├── 102303670.py        # CLI Mashup Program
├── app.py              # Flask Web Application
├── templates/
│   └── index.html      # Web UI page
├── README.md
└── .gitignore


---

# ▶️ Program 1 – Command Line Mashup

## Install Dependencies

pip install yt-dlp moviepy==1.0.3 pydub flask yagmail


## Usage

python 102303670.py "<SingerName>" <NumberOfVideos> <DurationSeconds> <OutputFileName>


## Example

python 102303670.py "Arijit Singh" 5 20 mashup.mp3


## Output Location

outputs/mashup.mp3


---

# 🌐 Program 2 – Web Application

## Run Server

python app.py


## Open Browser

http://127.0.0.1:5000


## Fill Form

- Singer Name
- Number of Videos
- Duration (seconds)
- Email Address

After submission:
- Mashup is generated
- Zipped automatically
- Sent to your email

---

# 📧 Gmail Setup (Important for Email Sending)

Google blocks normal passwords for apps.

Steps:

1. Enable 2-Step Verification in Gmail
2. Go to Google → App Passwords
3. Generate App Password for "Mail"
4. Replace in app.py:

yagmail.SMTP("your_email@gmail.com", "your_16_digit_app_password")


---

# ⚙️ How It Works

Step 1 → Search YouTube videos using yt-dlp  
Step 2 → Download videos  
Step 3 → Convert videos to audio using MoviePy  
Step 4 → Trim first Y seconds using pydub  
Step 5 → Merge all clips  
Step 6 → Save final mashup  
Step 7 → Zip and email to user  

---

# ✅ Assignment Requirements Covered

✔ Command line program  
✔ Correct parameters  
✔ Download videos  
✔ Convert to audio  
✔ Trim audio  
✔ Merge audio  
✔ Web service  
✔ Email delivery  

All requirements successfully implemented.

---

# 👨‍💻 Author

Karan Veer  
Roll No: 102303670  

---

# 📜 License

This project is created for academic and educational purposes only.
