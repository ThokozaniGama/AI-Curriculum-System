import time
import pyautogui
import pytesseract
import cv2
import numpy as np
import ollama
from PIL import Image


# FOR WINDOWS USERS: Update this path if needed
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# ==========================================
# 1. TEXT SEARCH ENGINE
# ==========================================
def search_keyword_on_screen(screenshot, keyword):
    """Scans the screen text for a specific word."""
    text = pytesseract.image_to_string(screenshot).lower()
    if keyword.lower() in text:
        print(f"🎯 KEYWORD FOUND: '{keyword}' is currently visible on your screen!")
        return True

    openfile = open("screenfile.txt", 'w')
    openfile.write(text)
    openfile.close()
    return False


# ==========================================
# 2. COLOR & OBJECT DETECTION ENGINE
# ==========================================
def detect_color_on_screen(screenshot, color_name="red"):
    """Detects if a specific color is prominent on the screen."""
    # Convert PIL Image to OpenCV format (BGR)
    open_cv_image = np.array(screenshot)
    open_cv_image = cv2.cvtColor(open_cv_image, cv2.COLOR_RGB2BGR)

    # Convert to HSV color space for better detection
    hsv = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2HSV)

    # Define color boundaries (Example: Rough range for a bright Red)
    if color_name == "red":
        lower_bound = np.array([0, 120, 70])
        upper_bound = np.array([10, 255, 255])

    # Create a mask to isolate the color
    mask = cv2.inRange(hsv, lower_bound, upper_bound)
    pixel_count = cv2.countNonZero(mask)

    # If more than 5000 pixels match, the color is present
    if pixel_count > 5000:
        print(f"🔴 COLOR DETECTED: Found a significant amount of {color_name} pixels ({pixel_count} px).")
        return True
    return False


# ==========================================
# 3. AI SUMMARY & EXPLANATION ENGINE
# ==========================================
def analyze_screen_with_ai(image_path="current_screen.png"):
    """Uses a vision AI model to look at the screen image and explain it."""
    print("🤖 Local AI is analyzing the screen content... Please wait...")
    try:
        response = ollama.chat(
            model='llama3.2-vision',
            messages=[{
                'role': 'user',
                'content': 'Describe what is happening on this computer screen. Summarize the active windows, text, or applications visible.',
                'images': [image_path]
            }]
        )
        print("\n🤖 AI ANALYSIS REPORT:")
        print(response['message']['content'])
        print("-" * 50)
    except Exception as e:
        print(f"AI Analysis failed. Make sure Ollama is running. Error: {e}")


# ==========================================
# MAIN AUTOMATION LOOP
# ==========================================
def start_complete_analysis():
    print("\nSystem initializing. Switch to your target screen now...")
    time.sleep(3)

    # 1. Take the dynamic screen capture
    screenshot = pyautogui.screenshot()

    # Save a temporary copy for the Vision AI tool to look at
    temp_image_path = "current_screen.png"
    screenshot.save(temp_image_path)

    print("\n=== STARTING THREE-POINT ANALYSIS ===\n")

    # Point 1: Search text for a keyword (Change "error" to any word you want)
    search_keyword_on_screen(screenshot, keyword="vector")

    # Point 2: Detect structural visual elements (Check for red alert zones/buttons)
    detect_color_on_screen(screenshot, color_name="red")

    # Point 3: Deep AI conceptual understanding
    analyze_screen_with_ai(temp_image_path)
