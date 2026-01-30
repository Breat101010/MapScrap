from playwright.sync_api import sync_playwright
import pandas as pd
import time
import random

def main():
    # 1. User Input (The Target)
    search_for = input("🎯 Enter Search Query (e.g., 'Coffee Shops in Bulawayo'): ")
    total_needed = int(input("🔢 How many leads do you want? (Try 10 for test): "))

    print(f"\n🚀 INITIALIZING HUNTER BOT FOR: {search_for}...")
    
    with sync_playwright() as p:
        # Launching the Ghost Browser (Headless=False so you can see it work)
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # 2. Go to Google Maps
        page.goto("https://www.google.com/maps", timeout=60000)
        page.wait_for_timeout(3000)
        
        # 3. Type Search Query
        page.locator('//input[@id="searchboxinput"]').fill(search_for)
        page.keyboard.press("Enter")
        page.wait_for_selector('//a[contains(@href, "https://www.google.com/maps/place")]', timeout=60000)
        
        print("✅ Target Locked. Commencing Data Extraction...")

        # 4. The "Infinite Scroll" Hack (Crucial for Maps)
        # We hover over the sidebar and scroll down to load more results
        results_panel = page.locator('div[role="feed"]')
        
        scraped_data = []
        previously_counted = 0
        
        while True:
            results_panel.hover()
            page.mouse.wheel(0, 5000) # Scroll down hard
            page.wait_for_timeout(3000) # Wait for load
            
            # Find all listing cards
            listings = page.locator('//div[contains(@class, "Nv2PK")]').all()
            count = len(listings)
            
            if count == previously_counted:
                print("⚠️ End of list reached or loading stuck.")
                break
            
            previously_counted = count
            print(f"📡 Scanning... Found {count} locations so far.")
            
            if count >= total_needed:
                break

        print(f"\n⛏️ Extracting Data from {len(listings[:total_needed])} locations...")

        # 5. Extract Details (The "Gold")
        for listing in listings[:total_needed]:
            try:
                # We extract the raw text from the card
                text = listing.inner_text().split('\n')
                
                # Basic Parsing (Logic to guess which line is what)
                name = text[0]
                
                # Try to find a phone number (simple check)
                phone = "N/A"
                for line in text:
                    if "+263" in line or any(char.isdigit() for char in line) and len(line) > 8:
                        phone = line
                        break
                        
                # Add to list
                scraped_data.append({
                    "Business Name": name,
                    "Details/Phone": phone,
                    "Search Term": search_for
                })
                print(f"   [+] Extracted: {name}")
                
            except Exception as e:
                print(f"   [x] Failed one item: {e}")

        # 6. Save to Excel/CSV
        browser.close()
        
        print("\n💾 SAVING DATA...")
        df = pd.read_json(pd.DataFrame(scraped_data).to_json())
        filename = f"{search_for.replace(' ', '_')}_Leads.csv"
        df.to_csv(filename, index=False)
        print(f"✅ MISSION COMPLETE. Data saved to: {filename}")

if __name__ == "__main__":
    main()