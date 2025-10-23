import os
import json
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

# Load environment variables from .env file (not needed here, but kept for structure)
load_dotenv()

# Simulated LLM response
def get_plan_from_llm(goal):
    print("⚠️ LLM is offline or unsupported — using simulated plan for:")
    print("📝 Goal:", goal)
    return json.dumps([
        {"action": "goto", "url": "https://www.wikipedia.org"},
        {"action": "fill", "selector": "input[name='search']", "text": "Python programming"},
        {"action": "click", "selector": "button[type='submit']"},
        {"action": "wait_for", "selector": "#firstHeading"}
    ])

# Execute the JSON plan using Playwright
def execute_plan(plan_json):
    try:
        steps = json.loads(plan_json)
    except json.JSONDecodeError:
        print("❌ Error: Failed to parse plan:\n", plan_json)
        return

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=800, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        for step in steps:
            action = step.get("action")
            if action == "goto":
                print(f"🔗 Navigating to {step['url']}")
                page.goto(step["url"])
            elif action == "fill":
                print(f"⌨️ Typing '{step['text']}' into {step['selector']}")
                page.fill(step["selector"], step["text"])
            elif action == "click":
                print(f"🖱️ Clicking {step['selector']}")
                page.click(step["selector"])
            elif action == "wait_for":
                print(f"⏳ Waiting for {step['selector']}")
                page.wait_for_selector(step["selector"])

        print("✅ Automation complete.")
        browser.close()

# Main entry point
if __name__ == "__main__":
    goal = input("🎯 Enter your goal (e.g., 'Search for Python on Wikipedia'): ")
    plan = get_plan_from_llm(goal)
    print("\n🧠 Using Plan:\n", plan)
    print("\n🚀 Running Automation...\n")
    execute_plan(plan)