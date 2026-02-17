import sqlite3
from datetime import datetime

class WorkoutTracker:
    def __init__(self, db_name='workout_progress.db'):
        self.db_name = db_name
        self.setup_database()
    
    def setup_database(self):
        """Create the database tables if they don't exist"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Table for tracking individual sets
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS workout_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                exercise_name TEXT NOT NULL,
                weight REAL NOT NULL,
                reps INTEGER NOT NULL,
                notes TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        print(f"✓ Database '{self.db_name}' is ready!")
    
    def log_set(self, exercise_name, weight, reps, notes=""):
        """Log a single set of an exercise"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute('''
            INSERT INTO workout_logs (date, exercise_name, weight, reps, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (date, exercise_name, weight, reps, notes))
        
        conn.commit()
        conn.close()
        
        print(f"✓ Logged: {exercise_name} - {weight}lbs x {reps} reps")
    
    def view_exercise_history(self, exercise_name, limit=10):
        """View the last N sets for a specific exercise"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT date, weight, reps, notes
            FROM workout_logs
            WHERE exercise_name = ?
            ORDER BY date DESC
            LIMIT ?
        ''', (exercise_name, limit))
        
        results = cursor.fetchall()
        conn.close()
        
        if results:
            print(f"\n{'='*60}")
            print(f"HISTORY FOR: {exercise_name}")
            print(f"{'='*60}")
            for date, weight, reps, notes in results:
                note_text = f" - {notes}" if notes else ""
                print(f"{date}: {weight}lbs x {reps} reps{note_text}")
            print(f"{'='*60}\n")
        else:
            print(f"No history found for {exercise_name}")
        
        return results
    
    def get_personal_best(self, exercise_name):
        """Get the heaviest weight ever lifted for an exercise"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT MAX(weight), reps, date
            FROM workout_logs
            WHERE exercise_name = ?
        ''', (exercise_name,))
        
        result = cursor.fetchone()
        conn.close()
        
        if result[0]:
            weight, reps, date = result
            print(f"💪 PR for {exercise_name}: {weight}lbs x {reps} reps ({date})")
            return weight
        else:
            print(f"No records found for {exercise_name}")
            return None
    
    def view_recent_workouts(self, days=7):
        """View all workouts from the last N days"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT date, exercise_name, weight, reps, notes
            FROM workout_logs
            WHERE date >= date('now', '-' || ? || ' days')
            ORDER BY date DESC
        ''', (days,))
        
        results = cursor.fetchall()
        conn.close()
        
        if results:
            print(f"\n{'='*60}")
            print(f"WORKOUTS FROM LAST {days} DAYS")
            print(f"{'='*60}")
            for date, exercise, weight, reps, notes in results:
                note_text = f" - {notes}" if notes else ""
                print(f"{date} | {exercise}: {weight}lbs x {reps}{note_text}")
            print(f"{'='*60}\n")
        else:
            print(f"No workouts in the last {days} days")


# Interactive CLI for quick logging
def quick_log():
    """Simple command-line interface for logging workouts"""
    tracker = WorkoutTracker()
    
    print("\n" + "="*60)
    print("WORKOUT TRACKER - Quick Log")
    print("="*60)
    
    while True:
        print("\n1. Log a set")
        print("2. View exercise history")
        print("3. Check personal best")
        print("4. View recent workouts")
        print("5. Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == "1":
            exercise = input("Exercise name: ").strip()
            weight = float(input("Weight (lbs): ").strip())
            reps = int(input("Reps: ").strip())
            notes = input("Notes (optional): ").strip()
            tracker.log_set(exercise, weight, reps, notes)
        
        elif choice == "2":
            exercise = input("Exercise name: ").strip()
            tracker.view_exercise_history(exercise)
        
        elif choice == "3":
            exercise = input("Exercise name: ").strip()
            tracker.get_personal_best(exercise)
        
        elif choice == "4":
            days = input("How many days back? (default 7): ").strip()
            days = int(days) if days else 7
            tracker.view_recent_workouts(days)
        
        elif choice == "5":
            print("\n💪 Keep up the good work!")
            break
        else:
            print("Invalid choice, try again")


if __name__ == "__main__":
    quick_log()
