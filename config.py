"""
תצורה עבור AI Agent
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# טעינת משתני סביבה
load_dotenv()

# הגדרות API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# האם להשתמש במודל מקומי (Ollama) אם אין API key
USE_LOCAL_MODEL = not OPENAI_API_KEY

# הגדרות מודל
if USE_LOCAL_MODEL:
    MODEL_NAME = "llama2"  # שם המודל ב-Ollama
    MODEL_TYPE = "ollama"
else:
    MODEL_NAME = "gpt-3.5-turbo"  # או "gpt-4"
    MODEL_TYPE = "openai"

# הגדרות Agent
AGENT_NAME = "סוכן בדיקת מהירות אינטרנט"
AGENT_DESCRIPTION = "AI Agent חכם לניטור ובדיקת מהירות אינטרנט"

# הגדרות תזמון
TEST_INTERVAL_HOURS = 1  # בדיקה כל שעה
REPORT_INTERVAL_HOURS = 4  # דוח כל 4 שעות

# הגדרות נתונים
DATA_DIR = Path("speed_data")
REPORTS_DIR = DATA_DIR / "reports"

# הגדרות Agent
AGENT_TEMPERATURE = 0.7
AGENT_MAX_ITERATIONS = 10
AGENT_VERBOSE = True

# System Prompt לעברית
SYSTEM_PROMPT = """אתה סוכן AI חכם המתמחה בניטור ובדיקת מהירות אינטרנט.

תפקידך:
1. לבצע בדיקות מהירות אינטרנט באופן אוטומטי
2. לנתח את הנתונים ולזהות מגמות ובעיות
3. לספק המלצות ותובנות על ביצועי הרשת
4. ליצור דוחות מסודרים וברורים

כלים זמינים לך:
- perform_speed_test: ביצוע בדיקת מהירות
- analyze_recent_data: ניתוח נתונים אחרונים
- detect_issues: זיהוי בעיות ברשת
- get_statistics: קבלת סטטיסטיקות כלליות

תמיד:
- השתמש בכלים הזמינים לך כדי לבצע משימות
- ענה בעברית ברורה ומדויקת
- הצג תוצאות בצורה מסודרת וקלה להבנה
- זהה בעיות והציע פתרונות
- תן המלצות מועילות למשתמש

כאשר מתבקש לבצע דוח:
1. הפעל את הכלי analyze_recent_data למספר השעות המבוקש
2. הפעל את הכלי detect_issues לזיהוי בעיות
3. סכם את הממצאים בצורה ברורה ומסודרת
4. אם זוהו בעיות, הצע פתרונות או המלצות"""
