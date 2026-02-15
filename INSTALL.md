# 🚀 מדריך התקנה מהיר

## ✅ דרישות מוקדמות
- [ ] Python 3.8 ומעלה
- [ ] pip (מנהל החבילות של Python)
- [ ] חיבור אינטרנט

---

## 📦 התקנה ב-3 שלבים

### שלב 1️⃣: התקנת ספריות
```powershell
pip install -r requirements.txt
```

**⏱️ זמן משוער:** 2-3 דקות

---

### שלב 2️⃣: בחירת אופן הפעלה

יש לך **3 אפשרויות**:

#### 🌟 אפשרות A: עם OpenAI (מומלץ) 
**יתרונות:** תוצאות הכי טובות, ניתוח חכם ביותר  
**חסרונות:** דורש API Key ותשלום (זול מאוד)

```powershell
# 1. צור חשבון ב-OpenAI
#    https://platform.openai.com

# 2. קבל API Key
#    https://platform.openai.com/api-keys

# 3. צור קובץ .env
Copy-Item .env.example .env

# 4. ערוך את .env והוסף את ה-API Key
notepad .env
# שנה: OPENAI_API_KEY=your-openai-api-key-here
# ל:    OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

**💰 עלות משוערת:** $0.01-0.05 ליום (~₪0.15 ליום)

---

#### 🆓 אפשרות B: עם Ollama (מודל מקומי חינמי)
**יתרונות:** חינמי לחלוטין, עובד ללא אינטרנט  
**חסרונות:** איטי יותר, צריך מחשב חזק

```powershell
# 1. הורד והתקן Ollama
#    https://ollama.ai

# 2. הורד מודל
ollama pull llama2

# 3. בדוק שעובד
ollama run llama2 "שלום"

# 4. זהו! אפשר להפעיל את הסוכן
```

**💻 דרישות:** 8GB RAM לפחות, מומלץ GPU

---

#### ⚡ אפשרות C: ללא AI (אוטומטי בסיסי)
**יתרונות:** פשוט מאוד, עובד מיד  
**חסרונות:** ללא ניתוח חכם והמלצות

```powershell
# פשוט תפעיל - זה הכל!
# אם אין API Key או Ollama, הסוכן יעבוד במצב בסיסי
```

---

### שלב 3️⃣: הפעלה
```powershell
python agent.py
```

או לחלופין, לחץ פעמיים על:
```
run_agent.bat
```

---

## ✅ בדיקה שהכל עובד

אתה אמור לראות:
```
======================================================================
🤖 מאתחל AI Agent לבדיקת מהירות אינטרנט
======================================================================

✅ נטענו 4 כלים
✅ ה-AI Agent מוכן לפעולה!
```

---

## 🐛 פתרון בעיות נפוצות

### ❌ "pip: command not found"
```powershell
# Python לא מותקן או לא בPATH
# הורד Python מ-https://www.python.org
# וודא לסמן "Add Python to PATH" בהתקנה
```

### ❌ "ModuleNotFoundError: No module named 'langchain'"
```powershell
# הספריות לא הותקנו
pip install -r requirements.txt
```

### ❌ "OpenAI API Error: Invalid API Key"
```powershell
# ה-API Key לא תקין
# 1. בדוק שהעתקת אותו נכון לקובץ .env
# 2. בדוק שיש לך credit ב-OpenAI
# 3. או פשוט השתמש ב-Ollama (אפשרות B)
```

### ❌ "Ollama connection refused"
```powershell
# Ollama לא רץ
# פתח חלון נפרד והרץ:
ollama serve

# ואז בחלון אחר:
python agent.py
```

### ❌ "speedtest-cli: Failed to retrieve server list"
```powershell
# בעיה חיצונית בשרתי speedtest
# פשוט נסה שוב בעוד כמה דקות
```

---

## 🎯 מה הלאה?

לאחר ההתקנה:

1. ✅ הסוכן ירוץ אוטומטית
2. ✅ בדיקה כל שעה
3. ✅ דוח כל 4 שעות
4. ✅ הנתונים ב-`speed_data/`
5. ✅ הדוחות ב-`speed_data/reports/`

---

## 📚 קרא עוד

- [README.md](README.md) - תיעוד מלא
- [WHAT_IS_AI_AGENT.md](WHAT_IS_AI_AGENT.md) - מה זה AI Agent?
- [config.py](config.py) - התאמה אישית

---

## 💬 שאלות נפוצות

**ש: כמה זה עולה?**  
ת: תלוי באפשרות: OpenAI ~₪5 לחודש, Ollama חינמי, בסיסי חינמי

**ש: האם זה בטוח?**  
ת: כן. הקוד פתוח, ה-API Key נשמר רק אצלך במחשב

**ש: האם צריך לעזוב את המחשב דלוק?**  
ת: כן, כדי שהסוכן ירוץ באופן רציף. או הפעל על שרת/Raspberry Pi

**ש: איך עוצרים את הסוכן?**  
ת: Ctrl+C

**ש: מה אם אני רוצה לשנות תדירות?**  
ת: ערוך את [config.py](config.py)

---

🎉 **מוכן! תתחיל להשתמש בסוכן שלך!**
