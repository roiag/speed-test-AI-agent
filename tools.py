"""
כלים (Tools) עבור ה-AI Agent
כל כלי מספק יכולת ספציפית לסוכן
"""

import speedtest
import json
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, List


class SpeedTestTools:
    """כלים לבדיקת מהירות אינטרנט"""
    
    def __init__(self, data_dir="speed_data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.data_file = self.data_dir / "speed_tests.json"
        self.reports_dir = self.data_dir / "reports"
        self.reports_dir.mkdir(exist_ok=True)
    
    def _load_data(self) -> List[Dict]:
        """טעינת נתונים קיימים"""
        if self.data_file.exists():
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def _save_data(self, data: List[Dict]):
        """שמירת נתונים"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def perform_speed_test(self, dummy: str = "") -> str:
        """
        מבצע בדיקת מהירות אינטרנט
        
        Returns:
            str: תוצאות הבדיקה בפורמט טקסט
        """
        try:
            print("⏳ מבצע בדיקת מהירות...")
            
            st = speedtest.Speedtest()
            st.get_best_server()
            
            download_speed = st.download() / 1_000_000  # Mbps
            upload_speed = st.upload() / 1_000_000  # Mbps
            ping = st.results.ping
            
            result = {
                "timestamp": datetime.now().isoformat(),
                "download_mbps": round(download_speed, 2),
                "upload_mbps": round(upload_speed, 2),
                "ping_ms": round(ping, 2),
                "server": st.results.server['sponsor'],
                "location": f"{st.results.server['name']}, {st.results.server['country']}"
            }
            
            # שמירת התוצאות
            data = self._load_data()
            data.append(result)
            self._save_data(data)
            
            print(f"✅ בדיקה הושלמה: ⬇️ {result['download_mbps']} Mbps | ⬆️ {result['upload_mbps']} Mbps | 📶 {result['ping_ms']} ms")
            
            return f"""בדיקת מהירות הושלמה בהצלחה:
- זמן: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
- מהירות הורדה: {result['download_mbps']} Mbps
- מהירות העלאה: {result['upload_mbps']} Mbps
- Ping: {result['ping_ms']} ms
- שרת: {result['server']}
- מיקום: {result['location']}

הנתונים נשמרו בהצלחה."""
            
        except Exception as e:
            error_msg = f"שגיאה בביצוע בדיקת מהירות: {str(e)}"
            print(f"❌ {error_msg}")
            
            # שמירת שגיאה
            data = self._load_data()
            data.append({
                "timestamp": datetime.now().isoformat(),
                "error": str(e)
            })
            self._save_data(data)
            
            return error_msg
    
    def analyze_recent_data(self, hours: str = "4") -> str:
        """
        מנתח נתונים אחרונים
        
        Args:
            hours: מספר השעות לניתוח (ברירת מחדל: 4)
            
        Returns:
            str: ניתוח הנתונים
        """
        try:
            hours_int = int(hours)
            data = self._load_data()
            
            if not data:
                return "אין נתונים זמינים לניתוח."
            
            # סינון נתונים תקינים
            valid_data = [d for d in data if 'error' not in d]
            
            if not valid_data:
                return "אין נתונים תקינים לניתוח."
            
            # סינון לפי טווח זמן
            cutoff_time = datetime.now() - timedelta(hours=hours_int)
            recent_data = [
                d for d in valid_data
                if datetime.fromisoformat(d['timestamp']) >= cutoff_time
            ]
            
            if not recent_data:
                return f"אין נתונים מ-{hours_int} השעות האחרונות."
            
            # חישוב סטטיסטיקות
            downloads = [d['download_mbps'] for d in recent_data]
            uploads = [d['upload_mbps'] for d in recent_data]
            pings = [d['ping_ms'] for d in recent_data]
            
            analysis = f"""ניתוח נתונים - {hours_int} שעות אחרונות:

📊 סטטיסטיקות ({len(recent_data)} בדיקות):

📥 מהירות הורדה:
  - ממוצע: {sum(downloads)/len(downloads):.2f} Mbps
  - מינימום: {min(downloads):.2f} Mbps
  - מקסימום: {max(downloads):.2f} Mbps
  - שונות: {max(downloads) - min(downloads):.2f} Mbps

📤 מהירות העלאה:
  - ממוצע: {sum(uploads)/len(uploads):.2f} Mbps
  - מינימום: {min(uploads):.2f} Mbps
  - מקסימום: {max(uploads):.2f} Mbps
  - שונות: {max(uploads) - min(uploads):.2f} Mbps

📶 Ping:
  - ממוצע: {sum(pings)/len(pings):.2f} ms
  - מינימום: {min(pings):.2f} ms
  - מקסימום: {max(pings):.2f} ms

⏰ טווח זמן: {datetime.fromisoformat(recent_data[0]['timestamp']).strftime('%d/%m/%Y %H:%M')} - {datetime.fromisoformat(recent_data[-1]['timestamp']).strftime('%d/%m/%Y %H:%M')}"""
            
            return analysis
            
        except Exception as e:
            return f"שגיאה בניתוח נתונים: {str(e)}"
    
    def detect_issues(self, dummy: str = "") -> str:
        """
        מזהה בעיות ברשת
        
        Returns:
            str: רשימת בעיות שזוהו
        """
        try:
            data = self._load_data()
            valid_data = [d for d in data if 'error' not in d]
            
            if len(valid_data) < 2:
                return "אין מספיק נתונים לזיהוי בעיות (נדרשות לפחות 2 בדיקות)."
            
            # ניתוח ה-10 בדיקות האחרונות
            recent = valid_data[-10:]
            issues = []
            
            # בדיקת מהירות נמוכה
            avg_download = sum(d['download_mbps'] for d in recent) / len(recent)
            if avg_download < 10:
                issues.append(f"⚠️ מהירות הורדה נמוכה מאוד: {avg_download:.2f} Mbps")
            elif avg_download < 50:
                issues.append(f"⚠️ מהירות הורדה נמוכה: {avg_download:.2f} Mbps")
            
            # בדיקת שונות גבוהה (חוסר יציבות)
            downloads = [d['download_mbps'] for d in recent]
            variance = max(downloads) - min(downloads)
            if variance > 30:
                issues.append(f"⚠️ אי-יציבות ברשת: שונות של {variance:.2f} Mbps במהירות הורדה")
            
            # בדיקת Ping גבוה
            avg_ping = sum(d['ping_ms'] for d in recent) / len(recent)
            if avg_ping > 100:
                issues.append(f"⚠️ Ping גבוה מאוד: {avg_ping:.2f} ms (עלול לגרום לעיכובים)")
            elif avg_ping > 50:
                issues.append(f"⚠️ Ping גבוה: {avg_ping:.2f} ms")
            
            # בדיקת שגיאות אחרונות
            recent_all = data[-10:]
            errors = [d for d in recent_all if 'error' in d]
            if errors:
                issues.append(f"⚠️ {len(errors)} שגיאות בבדיקות האחרונות")
            
            if not issues:
                return "✅ לא זוהו בעיות. הרשת פועלת בצורה תקינה!"
            
            return "בעיות שזוהו:\n" + "\n".join(issues)
            
        except Exception as e:
            return f"שגיאה בזיהוי בעיות: {str(e)}"
    
    def get_statistics(self, dummy: str = "") -> str:
        """
        מחזיר סטטיסטיקות כלליות
        
        Returns:
            str: סטטיסטיקות כלליות של כל הנתונים
        """
        try:
            data = self._load_data()
            valid_data = [d for d in data if 'error' not in d]
            
            if not valid_data:
                return "אין נתונים זמינים."
            
            downloads = [d['download_mbps'] for d in valid_data]
            uploads = [d['upload_mbps'] for d in valid_data]
            errors = [d for d in data if 'error' in d]
            
            first_test = datetime.fromisoformat(valid_data[0]['timestamp'])
            last_test = datetime.fromisoformat(valid_data[-1]['timestamp'])
            
            stats = f"""סטטיסטיקות כלליות:

📊 מידע כללי:
  - סה"כ בדיקות: {len(data)}
  - בדיקות תקינות: {len(valid_data)}
  - שגיאות: {len(errors)}
  
⏰ טווח זמן:
  - בדיקה ראשונה: {first_test.strftime('%d/%m/%Y %H:%M')}
  - בדיקה אחרונה: {last_test.strftime('%d/%m/%Y %H:%M')}
  
📥 מהירות הורדה (כל הזמנים):
  - ממוצע: {sum(downloads)/len(downloads):.2f} Mbps
  - מינימום: {min(downloads):.2f} Mbps
  - מקסימום: {max(downloads):.2f} Mbps
  
📤 מהירות העלאה (כל הזמנים):
  - ממוצע: {sum(uploads)/len(uploads):.2f} Mbps
  - מינימום: {min(uploads):.2f} Mbps
  - מקסימום: {max(uploads):.2f} Mbps"""
            
            return stats
            
        except Exception as e:
            return f"שגיאה בקבלת סטטיסטיקות: {str(e)}"

