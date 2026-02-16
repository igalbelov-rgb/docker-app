import os
import time
import urllib.request

# קריאת כתובת האתר ממשתני הסביבה (שהגדרנו ב-Compose)
site_url = os.getenv('SITE_URL', 'https://google.com')

print(f"--- Monitoring started for: {site_url} ---")

while True:
    try:
        status = urllib.request.urlopen(site_url).getcode()
        if status == 200:
            print(f"[{time.ctime()}] ✅ {site_url} is UP!")
    except Exception as e:
        print(f"[{time.ctime()}] ❌ {site_url} is DOWN! Error: {e}")
    
    # המתנה של 10 שניות בין בדיקה לבדיקה
    time.sleep(10)