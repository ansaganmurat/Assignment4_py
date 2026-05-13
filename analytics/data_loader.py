import csv
class DataLoader:
    #Task 2: DataLoader
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
        except Exception as e:
            print(f"Error loading CSV: {e}")

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("-" * 30)
        for s in self.students[:n]:
            print(
                f"{s.get('student_id')} | {s.get('age')} | {s.get('gender')} | {s.get('country')} GPA: {s.get('GPA')}")
        print("-" * 30)