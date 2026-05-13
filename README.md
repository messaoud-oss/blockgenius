# BlockGenius 🚀

**BlockGenius** is a specialized web platform for **cryptocurrency accounting, blockchain analytics, and whale tracking**. Built with Python (FastAPI) and modern web technologies.

## Features
- 📊 Real-time crypto market data & ticker service (CoinGecko + CryptoPanic APIs)
- 🌐 Multi-language support (English, Deutsch, العربية) with auto-translation
- 🐋 Whale transaction tracking & alerts
- 📈 Accounting & portfolio management tools
- 📰 Educational blog & resources
- 🛡️ Admin dashboard for content management (secret path)
- 💼 Services & packages management
- 📧 Newsletter subscription system
- 🔒 Security-first design with session-based admin authentication

## Tech Stack
- **Backend:** Python 3.14+, FastAPI, SQLite (aiosqlite)
- **Frontend:** HTML5, Tailwind CSS, JavaScript (Vanilla)
- **APIs:** CoinGecko (crypto prices), CryptoPanic (news), Google Translate (auto-translation)
- **Templating:** Jinja2
- **Server:** Uvicorn

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/blockgenius.git
cd blockgenius

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python main.py
```

The server will start at **http://localhost:8000**

## Admin Dashboard

The admin panel is accessible via a **secret path** for security:

1. Navigate to `http://localhost:8000/bg-management-gate-2026?access=granted`
2. Login with your admin credentials
3. Manage posts, services, features, social links, and site settings

> **Note:** The secret path and access key can be changed in `main.py` before deployment.

## Project Structure

```
blockgenius/
├── main.py                 # FastAPI application & routes
├── database.py             # SQLite database operations
├── ticker_service.py       # Crypto ticker & news service
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not committed)
├── .gitignore              # Git ignore rules
├── LICENSE                 # MIT License
├── README.md               # This file
├── static/
│   ├── css/
│   │   ├── style.css       # Main stylesheet
│   │   └── admin.css       # Admin panel styles
│   └── js/
│       ├── main.js         # Frontend JavaScript
│       └── admin.js        # Admin panel JavaScript
└── templates/
    ├── index.html          # Landing page
    ├── about.html          # About page
    ├── blog.html           # Blog listing
    ├── post.html           # Single blog post
    ├── services.html       # Services page
    ├── contact.html        # Contact page
    ├── privacy.html        # Privacy Policy
    ├── terms.html          # Terms of Service
    ├── cookies.html        # Cookie Policy
    ├── legal.html          # Legal Notice
    └── admin/              # Admin panel templates
        ├── dashboard.html
        ├── login.html
        ├── posts.html
        ├── post_form.html
        ├── services.html
        ├── service_form.html
        └── features.html
```

## Security

- Admin panel is hidden behind a **secret path** with an **access key**
- Admin sessions are encrypted and expire after 1 hour
- Email inputs are sanitized against XSS attacks
- SQLite database uses parameterized queries (no SQL injection)
- Environment variables for sensitive data (API keys, etc.)
- `.env` and `venv/` are excluded from version control

## Channel

🔔 **Follow us on Telegram:** [@blockgenius](https://t.me/blockgenius)

---

*BlockGenius — Your gateway to smart crypto intelligence.*
