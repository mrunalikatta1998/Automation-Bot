import os
import asyncio
import json
import google.generativeai as genai
from playwright.async_api import async_playwright
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.0-flash')

async def get_page_info(page):
    """Get current page information for the AI"""
    try:
        url = page.url
        title = await page.title()
        return f"Current URL: {url}\nPage Title: {title}"
    except:
        return "Unable to get page info"

async def run_ai_automation(goal):
    """Run AI-powered automation using Gemini"""
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=800)
        page = await browser.new_page()
        
        print(f"🎯 Goal: {goal}\n")
        
        # Start at Wikipedia
        await page.goto("https://www.wikipedia.org/")
        print("🌐 Opened Wikipedia\n")
        
        max_steps = 10
        actions_taken = []
        
        for step in range(max_steps):
            # Get current page state
            page_info = await get_page_info(page)
            
            # Build action history
            if step == 0:
                action_history = "No actions taken yet. This is the first step."
            else:
                action_history = f"Actions taken so far: {', '.join(actions_taken)}"
            
            # Create prompt for AI
            prompt = f"""Goal: {goal}

Current Page State:
{page_info}

Action History:
{action_history}

You are a web automation assistant. Decide the NEXT action to progress toward the goal.

CRITICAL RULES:
- If you already filled the search box, you MUST click the submit button next
- NEVER repeat the same action twice in a row
- Progress step-by-step toward completing the goal
- Once you see a results page that matches the goal, mark as done

Available actions:
1. fill - Type text into an input field (use when search box is empty)
2. click - Click a button or link (use to submit search or navigate)
3. done - Goal is complete (use when you're on the target page)

Examples:
- Step 1: {{"action": "fill", "selector": "input[name='search']", "text": "Python programming"}}
- Step 2: {{"action": "click", "selector": "button[type='submit']"}}
- Step 3: {{"action": "done", "reason": "Successfully found Python programming page"}}

Respond with ONLY valid JSON (no explanation, no markdown):"""
            
            # Get AI decision
            print(f"🤔 Step {step + 1}: Asking Gemini AI...")
            
            try:
                response = model.generate_content(prompt)
                ai_response = response.text.strip()
                
                # Clean up response (remove markdown if present)
                ai_response = ai_response.replace('```json', '').replace('```', '').strip()
                
                print(f"🧠 AI says: {ai_response}\n")
                
                # Parse and execute action
                action_data = json.loads(ai_response)
                action = action_data.get("action")
                
                if action == "done":
                    print(f"✅ {action_data.get('reason', 'Goal completed!')}")
                    break
                    
                elif action == "fill":
                    selector = action_data["selector"]
                    text = action_data["text"]
                    print(f"⌨️  Filling '{selector}' with '{text}'")
                    await page.fill(selector, text)
                    actions_taken.append(f"filled '{selector}' with '{text}'")
                    
                elif action == "click":
                    selector = action_data["selector"]
                    print(f"🖱️  Clicking '{selector}'")
                    await page.click(selector)
                    await page.wait_for_load_state("networkidle", timeout=5000)
                    actions_taken.append(f"clicked '{selector}'")
                    
            except json.JSONDecodeError as e:
                print(f"❌ AI gave invalid JSON: {e}")
                print(f"   Response was: {ai_response}")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                break
        
        print("\n🧹 Closing browser...")
        await browser.close()
        print("✅ Automation complete!")

# Main entry point
if __name__ == "__main__":
    goal = input("🎯 Enter your goal (e.g., 'Search for Python on Wikipedia'): ")
    asyncio.run(run_ai_automation(goal))