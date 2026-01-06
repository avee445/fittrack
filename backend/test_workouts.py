import requests

BASE_URL = "http://127.0.0.1:5000"


def test_workout_flow():
    print("--- בדיקת מערכת תוכניות אימון (Workout Plans) ---")

    # --- מבחן 1: יצירת תוכנית תקינה (המסלול הירוק) ---
    print("\n[Step 1] Creating a full workout plan...")

    valid_plan = {
        "member_id": 2,  # מיכל
        "trainer_id": 1,  # דנה המאמנת
        "title": "תוכנית כוח התחלתית",
        "exercises": [
            {
                "exercise_name": "סקוואט (Squat)",
                "sets": 3,
                "reps": "8-10",
                "target_weight": 40.5,
                "notes": "לשמור גב ישר"
            },
            {
                "exercise_name": "שכיבות סמיכה",
                "sets": 3,
                "reps": "MAX",
                "notes": "עד כשל"
            }
        ]
    }

    resp = requests.post(f"{BASE_URL}/workouts/", json=valid_plan)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")

    if resp.status_code == 201:
        data = resp.json()
        print(f"✅ Success! Created plan '{data['title']}' with {len(data['exercises'])} exercises.")
    else:
        print("❌ Failed to create valid plan.")
        return  # עוצרים אם זה נכשל

    # --- מבחן 2: ניסיון לחבל (ולידציה) ---
    print("\n[Step 2] Testing validation (Bad Data)...")

    bad_plan = {
        "member_id": 2,
        "trainer_id": 1,
        "title": "תוכנית גרועה",
        "exercises": [
            {
                "exercise_name": "ב",  # שם קצר מדי (מינימום 2 תווים)
                "sets": 0,  # סטים חייב להיות > 0
                "reps": "10"
            }
        ]
    }

    resp = requests.post(f"{BASE_URL}/workouts/", json=bad_plan)
    print(f"Status: {resp.status_code}")

    # אנחנו מצפים ל-400 Bad Request
    if resp.status_code == 400:
        print("✅ Success! System blocked bad data correctly.")
        print("Error details:", resp.json())
    else:
        print(f"❌ Failed! System accepted bad data (Status {resp.status_code}).")

    # --- מבחן 3: שליפת התוכניות של מיכל ---
    print("\n[Step 3] Fetching all plans for member 2...")
    resp = requests.get(f"{BASE_URL}/workouts/member/2")

    if resp.status_code == 200:
        plans = resp.json()
        print(f"✅ Success! Found {len(plans)} plans for member.")
    else:
        print("❌ Failed to fetch plans.")


if __name__ == "__main__":
    try:
        test_workout_flow()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure server is running! (python run.py)")