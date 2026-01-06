import requests

# כתובת השרת
BASE_URL = "http://127.0.0.1:5000"
MEMBER_ID = 2  # ב-Seed הגדרנו שמיכל (id=2) יש לה כרטיסייה


def test_checkin_flow():
    print(f"--- בדיקת כניסה (Check-in) למתאמן {MEMBER_ID} ---")

    # ניסיון כניסה ראשון
    print("\n[Step 1] Performing Check-in...")
    url = f"{BASE_URL}/members/{MEMBER_ID}/checkin"

    # שליחת בקשת POST ריקה (כי אין נתונים לשלוח, רק הפעולה עצמה)
    resp = requests.post(url, json={})

    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")

    # בדיקת התוצאה
    data = resp.json()
    if resp.status_code == 200 and "Access Granted" in data.get("message", ""):
        entries = data.get("entries_left")
        print(f"✅ Success! Access Granted. Entries left: {entries}")

        # אם נשאר 9 (כי התחלנו מ-10), הבדיקה עברה מצוין
        if entries == 9:
            print("🎉 Validated: Punch card was decremented correctly (10 -> 9).")
    else:
        print("❌ Failed: Check-in was not approved.")


if __name__ == "__main__":
    try:
        test_checkin_flow()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the server is running! (python run.py)")