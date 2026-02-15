"""
AI Agent לבדיקת מהירות אינטרנט
סוכן חכם שמבצע בדיקות, מנתח נתונים, מזהה בעיות ומייצר דוחות
"""

import time
import schedule
from datetime import datetime
from colorama import init, Fore, Style

from tools import SpeedTestTools
import config

# אתחול colorama
init(autoreset=True)


class InternetSpeedAIAgent:
    """AI Agent חכם לבדיקת מהירות אינטרנט"""
    
    def __init__(self):
        """אתחול ה-Agent"""
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}🤖 מאתחל AI Agent לבדיקת מהירות אינטרנט")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # יצירת ספריות נתונים
        config.DATA_DIR.mkdir(exist_ok=True)
        config.REPORTS_DIR.mkdir(exist_ok=True)
        
        # יצירת כלים
        self.tools = SpeedTestTools()
        print(f"{Fore.GREEN}✅ כלי הבדיקה והניתוח נטענו בהצלחה{Style.RESET_ALL}")
        
        # מונים
        self.test_count = 0
        self.report_count = 0
        
        print(f"{Fore.GREEN}✅ ה-Agent מוכן לפעולה!{Style.RESET_ALL}\n")
    
    def run_test(self):
        """הרצת בדיקת מהירות עם ניתוח חכם"""
        self.test_count += 1
        
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}🔍 בדיקה #{self.test_count} - {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # ביצוע בדיקת מהירות
        print(f"{Fore.YELLOW}📡 מבצע בדיקת מהירות אינטרנט...{Style.RESET_ALL}")
        result = self.tools.perform_speed_test()
        print(f"\n{Fore.GREEN}{result}{Style.RESET_ALL}")
        
        # ניתוח וזיהוי בעיות אוטומטי
        print(f"\n{Fore.YELLOW}🔍 מנתח את הנתונים ומזהה בעיות אפשריות...{Style.RESET_ALL}")
        issues = self.tools.detect_issues()
        print(f"\n{Fore.CYAN}{issues}{Style.RESET_ALL}\n")
        
        # בדיקה אם צריך לייצר דוח
        tests_per_report = config.REPORT_INTERVAL_HOURS // config.TEST_INTERVAL_HOURS
        if self.test_count % tests_per_report == 0:
            self.generate_report()
    
    def generate_report(self):
        """יצירת דוח מקיף עם ניתוח חכם"""
        self.report_count += 1
        
        print(f"\n{Fore.MAGENTA}{'='*70}")
        print(f"{Fore.MAGENTA}📊 דוח #{self.report_count} - {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"{Fore.MAGENTA}{'='*70}{Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}📈 מייצר דוח מפורט...{Style.RESET_ALL}\n")
        
        # ניתוח נתונים אחרונים
        print(f"{Fore.CYAN}📊 ניתוח סטטיסטי:{Style.RESET_ALL}")
        analysis = self.tools.analyze_recent_data(str(config.REPORT_INTERVAL_HOURS))
        print(f"{Fore.WHITE}{analysis}{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # זיהוי בעיות
        print(f"{Fore.CYAN}🔍 זיהוי בעיות:{Style.RESET_ALL}")
        issues = self.tools.detect_issues()
        print(f"{Fore.YELLOW}{issues}{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # סטטיסטיקות כלליות
        print(f"{Fore.CYAN}📈 סטטיסטיקות כלליות:{Style.RESET_ALL}")
        stats = self.tools.get_statistics()
        print(f"{Fore.WHITE}{stats}{Style.RESET_ALL}\n")
        
        # שמירת הדוח
        report_content = f"""דוח מהירות אינטרנט #{self.report_count}
{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}

{'='*70}
ניתוח סטטיסהי
{'='*70}

{analysis}

{'='*70}
זיהוי בעיות
{'='*70}

{issues}

{'='*70}
סטטיסטיקות כלליות
{'='*70}

{stats}
"""
        
        self._save_report(report_content)
        
        print(f"{Fore.MAGENTA}{'='*70}{Style.RESET_ALL}\n")
    
    def _save_report(self, content: str):
        """שמירת דוח לקובץ"""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        report_file = config.REPORTS_DIR / f"report_{timestamp}.txt"
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"{Fore.GREEN}💾 הדוח נשמר בהצלחה ב: {report_file}{Style.RESET_ALL}\n")
    
    def run(self):
        """הפעלת ה-Agent באופן אוטומטי"""
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}🚀 AI Agent מתחיל לפעול!")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}⏰ בדיקה כל: {config.TEST_INTERVAL_HOURS} שעה/שעות{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}📊 דוח כל: {config.REPORT_INTERVAL_HOURS} שעות{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}🛑 לעצירה: Ctrl+C{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        
        # תזמון משימות
        schedule.every(config.TEST_INTERVAL_HOURS).hours.do(self.run_test)
        
        try:
            # הרץ בדיקה ראשונית
            print(f"{Fore.GREEN}🚀 מבצע בדיקה ראשונית...{Style.RESET_ALL}")
            self.run_test()
            
            # לולאה אינסופית
            print(f"\n{Fore.YELLOW}⏱️  ממתין לבדיקה הבאה...{Style.RESET_ALL}\n")
            while True:
                schedule.run_pending()
                time.sleep(60)  # בדיקה כל דקה
                
        except KeyboardInterrupt:
            print(f"\n\n{Fore.RED}{'='*70}")
            print(f"{Fore.RED}🛑 Agent נעצר על ידי המשתמש")
            print(f"{Fore.RED}{'='*70}{Style.RESET_ALL}\n")
            
            # דוח סיכום אחרון
            if self.test_count > 0:
                print(f"{Fore.YELLOW}📊 מייצר דוח סיכום אחרון...{Style.RESET_ALL}\n")
                self.generate_report()
            
            print(f"\n{Fore.CYAN}📈 סיכום הפעילות:")
            print(f"   - בדיקות שבוצעו: {self.test_count}")
            print(f"   - דוחות שנוצרו: {self.report_count}")
            print(f"\n{Fore.GREEN}👋 להתראות!{Style.RESET_ALL}\n")


if __name__ == "__main__":
    # יצירת והפעלת ה-Agent
    agent = InternetSpeedAIAgent()
    agent.run()
