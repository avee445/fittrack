import requests

# כתובת השרת
BASE_URL = "http://127.0.0.1:5000"


def test_waitlist_logic():
    print("--- מתחיל בדיקת מערכת תורים (Waitlist) ---")

    # 1. ניסיון רישום של מתאמן מס' 2
    # (מכיוון שהקיבולת היא 1, ומתאמן 1 כבר נרשם ב-SEED, זה אמור להיכשל ולהיכנס לתור)
    print("\n[Step 1] Member 2 trying to register...")
    resp = requests.post(f"{BASE_URL}/classes/1/register", json={"member_id": 2})

    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")

    # בדיקה: האם הוא נכנס ל-Waitlist?
    if resp.json().get('status') == 'waitlist':
        print("✅ Success: Member 2 is correctly placed in Waitlist.")
    else:
        print("❌ Failed: Member 2 should be in waitlist.")
        return

    # 2. מתאמן מס' 1 מבטל את הרישום
    print("\n[Step 2] Member 1 cancelling registration...")
    resp = requests.post(f"{BASE_URL}/classes/1/cancel", json={"member_id": 1})

    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")

    # 3. וידוא שמתאמן 2 קודם אוטומטית (ננסה להירשם שוב כדי לראות סטטוס, או נבדוק בדרך אחרת)
    # לצורך הבדיקה הפשוטה, ננסה לרשום אותו שוב - המערכת אמורה להגיד שהוא כבר רשום (Registered)
    print("\n[Step 3] Checking Member 2 status (by trying to register again)...")
    resp = requests.post(f"{BASE_URL}/classes/1/register", json={"member_id": 2})

    response_data = resp.json()
    print(f"Response: {response_data}")

    # המערכת מחזירה שגיאה "Member already registered" אם הוא כבר בפנים
    # או שאפשר לבדוק ב-DB. בוא נסתמך על זה שאם הקידום עבד, הוא לא ב-waitlist יותר.
    if "already registered" in str(response_data) or response_data.get('status') == 'registered':
        print("✅ TEST PASSED: Member 2 was auto-promoted to Registered!")
    else:
        print("❌ TEST FAILED: Member 2 was not promoted.")


if __name__ == "__main__":
    try:
        test_waitlist_logic()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the server is running! (python run.py)")