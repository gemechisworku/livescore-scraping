# LiveScore Scraper

A Python web scraper for extracting football league standings from [livescore.com](https://www.livescore.com). This tool uses Playwright to handle JavaScript-rendered content and can export data to both JSON and CSV formats.

## Features

- ✅ Scrapes live football league standings from LiveScore.com
- ✅ Supports any league available on LiveScore
- ✅ Exports to JSON and/or CSV format
- ✅ Handles JavaScript-rendered content using Playwright
- ✅ Command-line interface with multiple options
- ✅ Clean, readable output

## Installation

### 1. Clone or download this repository

```bash
cd livescore-scraping
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Playwright browsers

```bash
python -m playwright install chromium
```

## Usage

### Basic Usage (Ethiopia Premier League - default)

```bash
python script.py
```

### Custom League

```bash
python script.py --url "https://www.livescore.com/en/football/england/premier-league/standings/" --name "Premier League"
```

### Export as CSV

```bash
python script.py --format csv
```

### Export as both JSON and CSV

```bash
python script.py --format both
```

### Custom output filename

```bash
python script.py --output my_standings
```

## Command-Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--url` | URL of the standings page | Ethiopia Premier League |
| `--name` | Name of the league (used in output files) | "Ethiopia Premier League" |
| `--format` | Output format: `json`, `csv`, or `both` | `json` |
| `--output` | Custom output filename (without extension) | Auto-generated from league name |

## Examples

### English Premier League

```bash
python script.py \
  --url "https://www.livescore.com/en/football/england/premier-league/standings/" \
  --name "Premier League" \
  --format both
```

### Spanish La Liga

```bash
python script.py \
  --url "https://www.livescore.com/en/football/spain/laliga/standings/" \
  --name "La Liga"
```

### German Bundesliga

```bash
python script.py \
  --url "https://www.livescore.com/en/football/germany/bundesliga/standings/" \
  --name "Bundesliga"
```

### Italian Serie A

```bash
python script.py \
  --url "https://www.livescore.com/en/football/italy/serie-a/standings/" \
  --name "Serie A"
```

## Output Format

### JSON Output

```json
[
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
]
```

### CSV Output

```csv
position,team,played,wins,draws,losses,goals_for,goals_against,goal_diff,points
1,Sidama Bunna SC,1,1,0,0,4,1,3,3
2,Bahir Dar City FC,1,1,0,0,3,1,2,3
```

## Finding League URLs

1. Go to [livescore.com](https://www.livescore.com)
2. Navigate to the league you want to scrape
3. Click on the "Standings" tab
4. Copy the URL from your browser
5. Make sure the URL ends with `/standings/`

Example URL format:
```
https://www.livescore.com/en/football/{country}/{league}/standings/
```

## Requirements

- Python 3.7+
- beautifulsoup4
- playwright
- Internet connection

## Troubleshooting

### Error: "Playwright not installed"

Run:
```bash
pip install playwright
python -m playwright install chromium
```

### Error: "Could not find standings table"

The page structure may have changed, or the URL may not be a valid standings page. Make sure:
- The URL ends with `/standings/`
- The league actually has standings available
- You have a stable internet connection

### Slow Performance

The script uses Playwright to render JavaScript, which can take a few seconds. This is normal. The script typically takes 5-15 seconds to complete.

## Notes

- This scraper is for educational purposes only
- Respect the website's terms of service and robots.txt
- Don't make too many requests in a short period
- The scraper may break if LiveScore changes their HTML structure

## License

MIT License - feel free to use and modify as needed.

## Author

Created for scraping football league standings data.

## Version

1.0.0 - Initial release

