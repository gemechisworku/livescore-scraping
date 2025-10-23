# 🚀 Quick Start Guide

## You're Almost There!

Both the backend and frontend are now running! 🎉

## 📍 Access Your Application

Open your browser and navigate to:

### Frontend (React UI)
```
http://localhost:3001
```
The React app should open automatically in your default browser.

### Backend API
```
http://localhost:5000
```
API endpoints:
- `GET  /api/health` - Check if API is running
- `GET  /api/leagues` - Get available leagues
- `POST /api/standings` - Scrape standings

## ✅ What's Running

✅ **Backend (Flask)** - Port 5000
- Web scraping API
- CORS enabled
- Ready to fetch standings

✅ **Frontend (React)** - Port 3001
- Beautiful responsive UI
- League selector
- Real-time refresh functionality

## 🎮 How to Use

1. **Select a League**
   - Use the dropdown menu to choose a league
   - Default: Ethiopia Premier League

2. **View Standings**
   - The table will load automatically
   - Shows position, team, stats, and points

3. **Refresh Data**
   - Click the "Refresh" button
   - Fetches latest data from LiveScore.com
   - Takes 5-15 seconds (scraping JavaScript content)

4. **Mobile Responsive**
   - Works on phones, tablets, and desktops
   - Try resizing your browser window!

## 🎨 Features to Try

### Color-Coded Positions
- 🥇 **Champion** (1st) - Gold highlight
- 🔵 **Qualification** (2nd) - Blue highlight  
- 🔴 **Relegation** (Bottom 3) - Red highlight

### Hover Effects
- Hover over teams for smooth animations
- Interactive buttons with visual feedback

### Loading States
- Beautiful spinner while fetching data
- Clear error messages if something goes wrong

## 🔧 Troubleshooting

### Frontend not loading?
```bash
# Check if React is running
# Open browser to: http://localhost:3001
# You should see the LiveScore Standings UI
```

### Backend not responding?
```bash
# Test the health endpoint
# Open browser to: http://localhost:5000/api/health
# You should see: {"status": "ok", "message": "..."}
```

### CORS errors in console?
- Make sure both servers are running
- Backend must be on port 5000
- Frontend must be on port 3001

### Scraping takes too long?
- This is normal! Playwright needs time to render JavaScript
- Typical scrape time: 5-15 seconds
- Be patient ⏳

## 🛑 How to Stop

Press `Ctrl+C` in each terminal window to stop the servers.

Or close the terminal windows.

## 📖 Next Steps

- Try different leagues (EPL, La Liga, Serie A, etc.)
- Watch the data update in real-time
- Check out the responsive design on mobile
- Read the full documentation in `FULLSTACK_README.md`

## 🎉 Enjoy!

Your LiveScore Standings app is ready to use!

---

**Need help?** Check `FULLSTACK_README.md` for detailed documentation.

