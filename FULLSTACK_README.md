# ⚽ LiveScore Standings - Full Stack Application

A beautiful, responsive full-stack web application for scraping and displaying football league standings from LiveScore.com in real-time.

![Tech Stack](https://img.shields.io/badge/React-18-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![Flask](https://img.shields.io/badge/Flask-3.0-red)

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Screenshots](#screenshots)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### Frontend (React)
- 🎨 **Modern, Responsive UI** - Beautiful gradient design that works on all devices
- 📱 **Mobile-First Design** - Optimized for phones, tablets, and desktops
- 🔄 **Real-time Refresh** - Update standings with a single click
- 🎯 **League Selector** - Choose from popular football leagues
- 📊 **Interactive Table** - Color-coded positions (Champion, Qualification, Relegation)
- ⚡ **Smooth Animations** - Delightful user experience with CSS animations
- 🎭 **Loading States** - Beautiful loading spinners and error handling

### Backend (Flask)
- 🚀 **RESTful API** - Clean, well-documented endpoints
- 🌐 **Web Scraping** - Playwright-based scraping of JavaScript-rendered content
- 🔒 **CORS Enabled** - Secure cross-origin requests
- 📦 **Modular Design** - Reusable scraping functions
- 🎯 **Error Handling** - Comprehensive error responses

## 🏗️ Architecture

```
┌─────────────┐         ┌─────────────┐         ┌──────────────┐
│   React     │ ──HTTP─→│   Flask     │ ──Web──→│ LiveScore.com│
│  Frontend   │ ←─JSON──│   Backend   │ ←Scrape─│              │
└─────────────┘         └─────────────┘         └──────────────┘
  Port 3001               Port 5000
```

**Data Flow:**
1. User selects a league and clicks refresh
2. React frontend sends POST request to Flask API
3. Flask API uses Playwright to scrape LiveScore.com
4. Scraped data is parsed and returned as JSON
5. React displays the data in a beautiful table

## 🚀 Quick Start

### Prerequisites

- **Node.js** (v14 or higher)
- **Python** (3.7 or higher)
- **npm** or **yarn**
- **pip**

### Installation & Run

**Option 1: Automated Setup (Windows)**

```bash
# 1. Install backend dependencies
cd backend
pip install -r requirements.txt
python -m playwright install chromium

# 2. Install frontend dependencies
cd ../frontend
npm install

# 3. Run both servers (use 2 terminals)

# Terminal 1 - Backend
cd backend
python api.py

# Terminal 2 - Frontend
cd frontend
npm start
```

**Option 2: Manual Setup**

See detailed instructions in [Installation](#installation) section below.

The application will open automatically at `http://localhost:3001`

## 📦 Installation

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment (recommended):**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install Playwright browsers:**
```bash
python -m playwright install chromium
```

5. **Run the Flask API:**
```bash
python api.py
```

The API will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install Node dependencies:**
```bash
npm install
```

3. **Start the React development server:**
```bash
npm start
```

The app will open automatically at `http://localhost:3001`

## 🎮 Usage

### Web Interface

1. **Open your browser** to `http://localhost:3001`
2. **Select a league** from the dropdown menu
3. **Click Refresh** to fetch the latest standings
4. **View the data** in the responsive table

### Available Leagues

- Ethiopia Premier League
- English Premier League
- Spanish La Liga
- Italian Serie A
- German Bundesliga
- French Ligue 1

### Features

- **Position Colors:**
  - 🥇 **Gold** - Champion (1st place)
  - 🔵 **Blue** - Qualification spots (2nd place)
  - 🔴 **Red** - Relegation zone (bottom 3)

- **Statistics Displayed:**
  - Position, Team Name
  - Played, Wins, Draws, Losses
  - Goals For, Goals Against (hidden on mobile)
  - Goal Difference
  - Points

## 📡 API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### 1. Get Standings
```http
POST /api/standings
Content-Type: application/json

{
  "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
  "league_name": "Ethiopia Premier League"
}
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "position": 1,
      "team": "Sidama Bunna SC",
      "played": 1,
      "wins": 1,
      "draws": 0,
      "losses": 0,
      "goals_for": 4,
      "goals_against": 1,
      "goal_diff": 3,
      "points": 3
    }
  ],
  "league_name": "Ethiopia Premier League",
  "count": 20
}
```

#### 2. Get Available Leagues
```http
GET /api/leagues
```

**Response:**
```json
{
  "success": true,
  "leagues": [
    {
      "name": "Ethiopia Premier League",
      "country": "Ethiopia",
      "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/"
    }
  ]
}
```

#### 3. Health Check
```http
GET /api/health
```

**Response:**
```json
{
  "status": "ok",
  "message": "LiveScore Scraper API is running"
}
```

## 📁 Project Structure

```
livescore-scraping/
├── backend/
│   ├── api.py                 # Flask API server
│   └── requirements.txt       # Python dependencies
├── frontend/
│   ├── public/               # Static files
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── Header.js
│   │   │   ├── Header.css
│   │   │   ├── LeagueSelector.js
│   │   │   ├── LeagueSelector.css
│   │   │   ├── StandingsTable.js
│   │   │   └── StandingsTable.css
│   │   ├── App.js           # Main app component
│   │   ├── App.css          # Main styles
│   │   └── index.js         # Entry point
│   └── package.json         # Node dependencies
├── script.py                # CLI scraper (original)
├── requirements.txt         # Main Python dependencies
└── README.md               # Original documentation
```

## 🛠️ Technologies Used

### Frontend
- **React 18** - UI framework
- **CSS3** - Styling with animations
- **Fetch API** - HTTP requests

### Backend
- **Flask 3.0** - Python web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Playwright** - Browser automation for scraping
- **BeautifulSoup4** - HTML parsing

### Development
- **Create React App** - React tooling
- **Python venv** - Virtual environment

## 🐛 Troubleshooting

### Backend Issues

**Error: "Module not found"**
```bash
# Make sure you're in the backend directory
cd backend
pip install -r requirements.txt
```

**Error: "Playwright browsers not installed"**
```bash
python -m playwright install chromium
```

**Port 5000 already in use**
```python
# In api.py, change the port:
app.run(debug=True, port=5001)
```

### Frontend Issues

**Error: "npm command not found"**
- Install Node.js from https://nodejs.org

**Port 3001 already in use**
- The app will ask if you want to use a different port (y/n)
- Or manually change PORT in `frontend/package.json` start script
- Or set environment variable: `set PORT=3002 && npm start` (Windows)

**CORS errors**
- Make sure Flask backend is running
- Check that Flask-CORS is installed: `pip install Flask-CORS`

### Scraping Issues

**Error: "Could not find standings table"**
- The LiveScore website structure may have changed
- Check if the URL is correct and accessible
- Ensure you have a stable internet connection

**Slow performance**
- This is normal - Playwright needs time to render JavaScript
- Typical scrape time: 5-15 seconds

## 📱 Responsive Breakpoints

- **Desktop**: > 768px - Full table with all columns
- **Tablet**: 481px - 768px - Optimized layout
- **Mobile**: < 480px - Compact view, hiding Goals For/Against

## 🎨 Color Scheme

- **Primary**: Purple gradient (#667eea → #764ba2)
- **Secondary**: Blue gradient (#1e3c72 → #2a5298)
- **Success**: Green (#28a745)
- **Danger**: Red (#dc3545)
- **Warning**: Gold (#ffd700)

## 🤝 Contributing

This is a personal project, but suggestions are welcome!

## ⚖️ Legal Notice

This tool is for **educational purposes only**. Please:
- Respect LiveScore.com's terms of service
- Don't make excessive requests
- Use responsibly

## 📄 License

MIT License - Feel free to use and modify

## 👨‍💻 Author

Built with ❤️ for football fans everywhere!

## 🔮 Future Enhancements

- [ ] Add match results and fixtures
- [ ] Team detail pages
- [ ] Historical data tracking
- [ ] Export to PDF/Excel
- [ ] Dark mode toggle
- [ ] Multi-language support
- [ ] PWA support for offline viewing
- [ ] Real-time WebSocket updates

## 📞 Support

Having issues? Check the [Troubleshooting](#troubleshooting) section or create an issue.

---

**Enjoy tracking your favorite football leagues! ⚽🎉**

