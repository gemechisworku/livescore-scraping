#!/usr/bin/env python3
"""
Flask API for LiveScore Scraper
Provides endpoints to scrape and serve football standings data
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from bs4 import BeautifulSoup
import re
import os
import sys

# Add parent directory to path to import scraper
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

def scrape_page(url, selector, parser_func):
    """
    Generic scraper for LiveScore pages
    
    Args:
        url: The full URL to scrape
        selector: CSS selector to wait for
        parser_func: Function to parse the HTML content
    
    Returns:
        Result from parser_func
    """
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
            )
            
            page.goto(url, wait_until="networkidle", timeout=30000)
            if selector == "#__NEXT_DATA__":
                # For script tags, wait for them to exist (not be visible)
                page.wait_for_selector(selector, timeout=15000, state="attached")
            else:
                page.wait_for_selector(selector, timeout=15000)
            
            html = page.content()
            browser.close()
        
        soup = BeautifulSoup(html, 'html.parser')
        return parser_func(soup)
        
    except Exception as e:
        print(f"Error scraping: {e}")
        return None


def parse_standings(soup):
    """Parse standings table from HTML"""
    table = soup.find('table', class_='Yg')
    if not table:
        return None
    
    standings = []
    rows = table.find('tbody').find_all('tr')
    
    for row in rows:
        try:
            pos_cell = row.find('td', {'data-id': 'c-pos'})
            position_text = pos_cell.get_text(strip=True) if pos_cell else ""
            position = int(re.search(r'^\d+', position_text).group()) if re.search(r'^\d+', position_text) else None
            
            name_cell = row.find('td', {'data-id': 'c-nm'})
            team = name_cell.get_text(strip=True) if name_cell else ""
            
            row_id = row.get('data-id', '').replace('rw-', '')
            
            played = row.find('td', {'data-id': f'{row_id}_lg-cl_played'})
            wins = row.find('td', {'data-id': f'{row_id}_lg-cl_wins'})
            draws = row.find('td', {'data-id': f'{row_id}_lg-cl_draws'})
            losses = row.find('td', {'data-id': f'{row_id}_lg-cl_losses'})
            goals_for = row.find('td', {'data-id': f'{row_id}_lg-cl_goalsFor'})
            goals_against = row.find('td', {'data-id': f'{row_id}_lg-cl_goalsAgainst'})
            goal_diff = row.find('td', {'data-id': f'{row_id}_lg-cl_goalsDiff'})
            points = row.find('td', {'data-id': f'{row_id}_lg-cl_points'})
            
            standings.append({
                "position": position,
                "team": team,
                "played": int(played.get_text(strip=True)) if played else 0,
                "wins": int(wins.get_text(strip=True)) if wins else 0,
                "draws": int(draws.get_text(strip=True)) if draws else 0,
                "losses": int(losses.get_text(strip=True)) if losses else 0,
                "goals_for": int(goals_for.get_text(strip=True)) if goals_for else 0,
                "goals_against": int(goals_against.get_text(strip=True)) if goals_against else 0,
                "goal_diff": int(goal_diff.get_text(strip=True)) if goal_diff and goal_diff.get_text(strip=True) != '-' else 0,
                "points": int(points.get_text(strip=True)) if points else 0,
            })
        except Exception as e:
            print(f"Warning: Could not parse row: {e}")
            continue
    
    return standings


def parse_matches(soup):
    """
    Parse fixtures/results from __NEXT_DATA__ JSON
    LiveScore embeds all match data in a script tag as JSON.
    Note: LiveScore may only provide 5-10 matches in initial load.
    """
    matches = []
    
    try:
        # Find the __NEXT_DATA__ script tag
        next_data_script = soup.find('script', id='__NEXT_DATA__')
        
        if not next_data_script:
            print("Warning: Could not find __NEXT_DATA__ script tag")
            return []
        
        # Parse the JSON
        page_data = json.loads(next_data_script.string)
        
        # Navigate to the events data
        page_props = page_data.get('props', {})
        page_props_data = page_props.get('pageProps', {})
        initial_data = page_props_data.get('initialData', {})
        stages = initial_data.get('stages', [])
        
        print(f"Found {len(stages)} stage(s)")
        
        # Extract events from all stages
        for i, stage in enumerate(stages):
            events = stage.get('events', [])
            print(f"  - Stage {i} has {len(events)} events")
            
            for event in events:
                try:
                    # Parse datetime string (format: 20251023120000)
                    datetime_str = event.get('startDateTimeString', '')
                    if datetime_str and len(datetime_str) >= 12:
                        year = datetime_str[0:4]
                        month = datetime_str[4:6]
                        day = datetime_str[6:8]
                        hour = datetime_str[8:10]
                        minute = datetime_str[10:12]
                        date = f"{day}/{month}/{year}"
                        time = f"{hour}:{minute}"
                    else:
                        date = "TBD"
                        time = "TBD"
                    
                    # Get scores (empty for fixtures, filled for results)
                    home_score = event.get('homeTeamScore', '') or '-'
                    away_score = event.get('awayTeamScore', '') or '-'
                    
                    # Get status
                    status = event.get('eventStatus', 'UNKNOWN')
                    status_desc = event.get('statusDescription', '')
                    
                    # Determine display status
                    if status == 'FINISHED':
                        display_status = 'FT'
                    elif status == 'IN_PROGRESS':
                        display_status = 'LIVE'
                    elif status == 'UPCOMING':
                        display_status = time
                    else:
                        display_status = status_desc or time
                    
                    match_data = {
                        'match_id': event.get('id', ''),
                        'home_team': event.get('homeTeamName', 'Unknown'),
                        'away_team': event.get('awayTeamName', 'Unknown'),
                        'home_score': str(home_score) if home_score != '-' else '-',
                        'away_score': str(away_score) if away_score != '-' else '-',
                        'date': date,
                        'time': display_status,
                        'status': status,
                        'slug': event.get('slug', '')
                    }
                    
                    matches.append(match_data)
                    
                except Exception as e:
                    print(f"Error parsing event: {e}")
                    continue
        
        print(f"Successfully parsed {len(matches)} matches from JSON")
        print(f"Note: LiveScore provides {len(matches)} matches in initial page load")
        
        # Return up to 10 matches
        matches = matches[:10]
        print(f"Returning {len(matches)} matches")
        
    except Exception as e:
        print(f"Error in parse_matches: {e}")
        import traceback
        traceback.print_exc()
    
    return matches


def scrape_standings(url):
    """Scrape standings from a LiveScore URL"""
    return scrape_page(url, "table.Yg", parse_standings)


def scrape_fixtures(url):
    """Scrape fixtures from a LiveScore URL"""
    return scrape_page(url, "#__NEXT_DATA__", parse_matches)


def scrape_results(url):
    """Scrape results from a LiveScore URL"""
    return scrape_page(url, "#__NEXT_DATA__", parse_matches)


@app.route('/api/standings', methods=['POST'])
def get_standings():
    """
    POST endpoint to scrape standings from a given URL
    
    Request body:
        {
            "url": "https://www.livescore.com/en/football/...",
            "league_name": "League Name" (optional)
        }
    
    Returns:
        {
            "success": true,
            "data": [...],
            "league_name": "...",
            "count": 20
        }
    """
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({
            'success': False,
            'error': 'URL is required'
        }), 400
    
    url = data['url']
    league_name = data.get('league_name', 'Unknown League')
    
    print(f"Scraping standings for: {league_name}")
    print(f"URL: {url}")
    
    standings = scrape_standings(url)
    
    if standings is None:
        return jsonify({
            'success': False,
            'error': 'Failed to scrape standings'
        }), 500
    
    return jsonify({
        'success': True,
        'data': standings,
        'league_name': league_name,
        'count': len(standings)
    })


@app.route('/api/fixtures', methods=['POST'])
def get_fixtures():
    """
    POST endpoint to scrape fixtures from a given URL
    """
    print("=== FIXTURES API CALLED ===")
    data = request.get_json()
    
    if not data or 'url' not in data:
        print("ERROR: No URL provided")
        return jsonify({
            'success': False,
            'error': 'URL is required'
        }), 400
    
    url = data['url']
    league_name = data.get('league_name', 'Unknown League')
    
    print(f"Scraping fixtures for: {league_name}")
    print(f"URL: {url}")
    
    try:
        fixtures = scrape_fixtures(url)
        print(f"Scrape function returned: {fixtures}")
        print(f"Type: {type(fixtures)}")
        print(f"Length: {len(fixtures) if fixtures else 'None'}")
        
        # fixtures will be an empty list if nothing found, not None
        if fixtures is None:
            fixtures = []
        
        print(f"Final fixtures count: {len(fixtures)}")
        
        return jsonify({
            'success': True,
            'data': fixtures,
            'league_name': league_name,
            'count': len(fixtures),
            'message': 'No fixtures found' if len(fixtures) == 0 else None
        })
    except Exception as e:
        print(f"Error scraping fixtures: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Failed to scrape fixtures: {str(e)}'
        }), 500


@app.route('/api/results', methods=['POST'])
def get_results():
    """
    POST endpoint to scrape results from a given URL
    """
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({
            'success': False,
            'error': 'URL is required'
        }), 400
    
    url = data['url']
    league_name = data.get('league_name', 'Unknown League')
    
    print(f"Scraping results for: {league_name}")
    print(f"URL: {url}")
    
    try:
        results = scrape_results(url)
        
        # results will be an empty list if nothing found, not None
        if results is None:
            results = []
        
        return jsonify({
            'success': True,
            'data': results,
            'league_name': league_name,
            'count': len(results),
            'message': 'No results found' if len(results) == 0 else None
        })
    except Exception as e:
        print(f"Error scraping results: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Failed to scrape results: {str(e)}'
        }), 500


@app.route('/api/leagues', methods=['GET'])
def get_leagues():
    """
    GET endpoint to return predefined popular leagues
    """
    leagues = [
        {
            "name": "Ethiopia Premier League",
            "country": "Ethiopia",
            "standings_url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
            "fixtures_url": "https://www.livescore.com/en/football/ethiopia/premier-league/fixtures/",
            "results_url": "https://www.livescore.com/en/football/ethiopia/premier-league/results/"
        },
        {
            "name": "English Premier League",
            "country": "England",
            "standings_url": "https://www.livescore.com/en/football/england/premier-league/standings/",
            "fixtures_url": "https://www.livescore.com/en/football/england/premier-league/fixtures/",
            "results_url": "https://www.livescore.com/en/football/england/premier-league/results/"
        },
        {
            "name": "La Liga",
            "country": "Spain",
            "standings_url": "https://www.livescore.com/en/football/spain/laliga/standings/",
            "fixtures_url": "https://www.livescore.com/en/football/spain/laliga/fixtures/",
            "results_url": "https://www.livescore.com/en/football/spain/laliga/results/"
        },
        {
            "name": "Serie A",
            "country": "Italy",
            "standings_url": "https://www.livescore.com/en/football/italy/serie-a/standings/",
            "fixtures_url": "https://www.livescore.com/en/football/italy/serie-a/fixtures/",
            "results_url": "https://www.livescore.com/en/football/italy/serie-a/results/"
        },
        {
            "name": "Bundesliga",
            "country": "Germany",
            "standings_url": "https://www.livescore.com/en/football/germany/bundesliga/standings/",
            "fixtures_url": "https://www.livescore.com/en/football/germany/bundesliga/fixtures/",
            "results_url": "https://www.livescore.com/en/football/germany/bundesliga/results/"
        },
        {
            "name": "Ligue 1",
            "country": "France",
            "standings_url": "https://www.livescore.com/en/football/france/ligue-1/standings/",
            "fixtures_url": "https://www.livescore.com/en/football/france/ligue-1/fixtures/",
            "results_url": "https://www.livescore.com/en/football/france/ligue-1/results/"
        }
    ]
    
    return jsonify({
        'success': True,
        'leagues': leagues
    })


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'message': 'LiveScore Scraper API is running'
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)

