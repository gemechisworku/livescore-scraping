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

def scrape_standings(url):
    """
    Scrape standings from a LiveScore URL
    
    Args:
        url: The full URL to the standings page
    
    Returns:
        list: A list of dictionaries containing team standings
    """
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            # Launch browser in headless mode
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
            )
            
            # Navigate to the standings page
            page.goto(url, wait_until="networkidle", timeout=30000)
            
            # Wait for the standings table to appear
            page.wait_for_selector("table.Yg", timeout=15000)
            
            # Get the HTML content
            html = page.content()
            browser.close()
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Find the standings table
        table = soup.find('table', class_='Yg')
        
        if not table:
            return None
        
        standings = []
        rows = table.find('tbody').find_all('tr')
        
        for row in rows:
            try:
                # Get position
                pos_cell = row.find('td', {'data-id': 'c-pos'})
                position_text = pos_cell.get_text(strip=True) if pos_cell else ""
                position = int(re.search(r'^\d+', position_text).group()) if re.search(r'^\d+', position_text) else None
                
                # Get team name
                name_cell = row.find('td', {'data-id': 'c-nm'})
                team = name_cell.get_text(strip=True) if name_cell else ""
                
                # Get row ID to construct data-id for stats
                row_id = row.get('data-id', '').replace('rw-', '')
                
                # Get stats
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
        
    except Exception as e:
        print(f"Error scraping: {e}")
        return None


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


@app.route('/api/leagues', methods=['GET'])
def get_leagues():
    """
    GET endpoint to return predefined popular leagues
    """
    leagues = [
        {
            "name": "Ethiopia Premier League",
            "country": "Ethiopia",
            "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/"
        },
        {
            "name": "English Premier League",
            "country": "England",
            "url": "https://www.livescore.com/en/football/england/premier-league/standings/"
        },
        {
            "name": "La Liga",
            "country": "Spain",
            "url": "https://www.livescore.com/en/football/spain/laliga/standings/"
        },
        {
            "name": "Serie A",
            "country": "Italy",
            "url": "https://www.livescore.com/en/football/italy/serie-a/standings/"
        },
        {
            "name": "Bundesliga",
            "country": "Germany",
            "url": "https://www.livescore.com/en/football/germany/bundesliga/standings/"
        },
        {
            "name": "Ligue 1",
            "country": "France",
            "url": "https://www.livescore.com/en/football/france/ligue-1/standings/"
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

