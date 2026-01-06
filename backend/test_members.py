import requests
import random

BASE_URL = "http://127.0.0.1:5000"


def test_create_member():
    print("--- בדיקת יצירת מתאמן (Validation) ---")

    # ניצור מספר אקראי כדי לא לקבל שגיאה ש"תעודת הזהות כבר קיימת" אם מריצים פעמיים
    rand_id = str(random.randint(100000000, 999999999))
    rand_phone = f"050-{random.randint(1000000, 9999999)}"

    # מקרה 1: טלפון לא תקין
    print("\n[Case 1] Trying to create member with INVALID phone ('1234')...")
    bad_member = {
        "full_name": "Test User",
        "email": "bad_phone@test.com",
        "phone": "1234",
        "id_number": rand_id  # חובה לשלוח, גם כשבודקים טלפון
    }

    resp = requests.post(f"{BASE_URL}/members/", json=bad_member)
    print(f"Status: {resp.status_code}")

    # התיקון שעשינו בשרת מחזיר רשימה של שגיאות
    if resp.status_code == 400:
        print("✅ Success: The system blocked the invalid phone number!")
    else:
        print(f"❌ Failed: System accepted bad phone number. Response: {resp.text}")

    # מקרה 2: תקין לחלוטין
    print("\n[Case 2] Trying to create member with VALID details...")
    good_member = {
        "full_name": "Good User",
        "email": f"good_{rand_id}@test.com",  # אימייל ייחודי
        "phone": rand_phone,
        "id_number": rand_id  # ת"ז תקינה (9 ספרות)
    }

    resp = requests.post(f"{BASE_URL}/members/", json=good_member)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")

    if resp.status_code == 201:
        print("✅ Success: Valid member created!")
    else:
        print("❌ Failed: Could not create valid member.")


if __name__ == "__main__":
    try:
        test_create_member()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure server is running!")