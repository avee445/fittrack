from app import create_app
from config import Config

# יצירת האפליקציה עם ההגדרות שלנו
app = create_app(Config)

if __name__ == '__main__':
    # הפעלת השרת במצב Debug כדי לראות שגיאות בזמן אמת
    app.run(debug=True)