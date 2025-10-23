from playwright.sync_api import sync_playwright, TimeoutError

def run_bot():
    """
    Main automation function that searches Wikipedia for Python programming.
    Returns a dictionary with status and message.
    """
    with sync_playwright() as p:
        # Launch Chromium maximized
        browser = p.chromium.launch(headless=False, slow_mo=800, args=["--start-maximized"])
        
        # Create a context with no fixed viewport (lets it fill the whole screen)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        try:
            print("🟢 Opening Wikipedia...")
            page.goto("https://www.wikipedia.org/", timeout=30000)
            
            print("🟢 Typing search query...")
            page.fill("input[name='search']", "Python programming")
            
            print("🟢 Clicking search button...")
            page.click("button[type='submit']")
            
            print("🟢 Waiting for result page...")
            page.wait_for_selector("#firstHeading", timeout=10000)
            
            heading = page.inner_text("#firstHeading")
            
            if "Python" in heading:
                print("✅ Success! Python page found.")
                return {"status": "success", "message": f"✅ Success! Found page: {heading}"}
            else:
                print("⚠️ Page loaded but unexpected heading:", heading)
                return {"status": "warning", "message": f"⚠️ Unexpected heading: {heading}"}
        
        except TimeoutError:
            print("❌ Timeout — page took too long to load.")
            return {"status": "error", "message": "❌ Timeout — page took too long to load."}
        
        except Exception as e:
            print("❌ Error occurred:", e)
            return {"status": "error", "message": f"❌ Error occurred: {str(e)}"}
        
        finally:
            browser.close()
            print("🧹 Browser closed.")

if __name__ == "__main__":
    result = run_bot()
    print("\n📊 Final Result:", result)