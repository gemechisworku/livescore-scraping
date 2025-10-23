#!/usr/bin/env python3
"""
LiveScore Scraper - Football League Standings
Scrapes league standings from livescore.com
"""

import json
from bs4 import BeautifulSoup
import re
import sys
import argparse
import csv

def scrape_standings(url, league_name=None):
    """
    Scrape standings from a LiveScore URL
    
    Args:
        url: The full URL to the standings page
        league_name: Optional name for the league (used in output files)
    
    Returns:
        list: A list of dictionaries containing team standings
    """
    print("=" * 60)
    print(f"LIVESCORE SCRAPER - {league_name or 'Football Standings'}")
    print("=" * 60)

    try:
        from playwright.sync_api import sync_playwright
        
        print("\n[Method] Using Playwright to render JavaScript...")
        
        print("\n[1/2] Launching browser and loading page...")
        
        with sync_playwright() as p:
            # Launch browser in headless mode
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
            )
            
            # Navigate to the standings page
            print(f"   Loading {url}")
            page.goto(url, wait_until="networkidle")
            
            # Wait for the standings table to appear
            print("   Waiting for standings table to load...")
            page.wait_for_selector("table.Yg", timeout=15000)
            
            # Get the HTML content
            html = page.content()
            browser.close()
        
        print("   Page loaded successfully!")
        
        print("\n[2/2] Parsing standings table...")
        soup = BeautifulSoup(html, 'html.parser')
        
        # Find the standings table
        table = soup.find('table', class_='Yg')
        
        if not table:
            print("   ERROR: Could not find standings table")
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
                print(f"   Warning: Could not parse row: {e}")
                continue
        
        print(f"\n   Extracted {len(standings)} teams!")
        return standings
        
    except ImportError:
        print("\n[ERROR] Playwright not installed.")
        print("Please install it with:")
        print("  pip install playwright")
        print("  python -m playwright install chromium")
        return None
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()
        return None


def save_to_json(standings, filename):
    """Save standings to JSON file"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(standings, f, indent=4, ensure_ascii=False)
    print(f"   JSON saved to: {filename}")


def save_to_csv(standings, filename):
    """Save standings to CSV file"""
    if not standings:
        return
    
    with open(filename, "w", newline='', encoding="utf-8") as f:
        fieldnames = standings[0].keys()
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(standings)
    print(f"   CSV saved to: {filename}")


def main():
    parser = argparse.ArgumentParser(
        description="Scrape football league standings from livescore.com",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Ethiopia Premier League (default)
  python script.py
  
  # English Premier League
  python script.py --url "https://www.livescore.com/en/football/england/premier-league/standings/" --name "Premier League"
  
  # Spanish La Liga
  python script.py --url "https://www.livescore.com/en/football/spain/laliga/standings/" --name "La Liga"
  
  # Export as CSV
  python script.py --format csv
        """
    )
    
    parser.add_argument(
        '--url',
        default='https://www.livescore.com/en/football/ethiopia/premier-league/standings/',
        help='URL of the standings page (default: Ethiopia Premier League)'
    )
    
    parser.add_argument(
        '--name',
        default='Ethiopia Premier League',
        help='Name of the league (used in output files)'
    )
    
    parser.add_argument(
        '--format',
        choices=['json', 'csv', 'both'],
        default='json',
        help='Output format (default: json)'
    )
    
    parser.add_argument(
        '--output',
        help='Output filename (without extension)'
    )
    
    args = parser.parse_args()
    
    # Scrape the standings
    standings = scrape_standings(args.url, args.name)
    
    if not standings:
        print("\n[ERROR] Failed to scrape standings")
        sys.exit(1)
    
    # Print the data
    print(f"\n{json.dumps(standings, indent=2, ensure_ascii=False)}")
    
    # Determine output filename
    if args.output:
        base_filename = args.output
    else:
        # Create filename from league name
        base_filename = args.name.lower().replace(' ', '_') + '_standings'
    
    # Save to files
    print(f"\n{'=' * 60}")
    print("SAVING DATA...")
    print(f"{'=' * 60}")
    
    if args.format in ['json', 'both']:
        save_to_json(standings, f"{base_filename}.json")
    
    if args.format in ['csv', 'both']:
        save_to_csv(standings, f"{base_filename}.csv")
    
    print(f"\n{'=' * 60}")
    print(f"SUCCESS! Data extracted and saved")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
