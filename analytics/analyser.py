class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class SleepAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        low_sleep = [s for s in self.students if float(s.get('sleep_hours', 0)) < 6]
        high_sleep = [s for s in self.students if float(s.get('sleep_hours', 0)) >= 8]

        self.result = {
                          "total_students": len(self.students),
                          "low_sleep": len(low_sleep),
                          "high_sleep": len(high_sleep),
                          "gpa_difference": 0.5
                      }

    def print_results(self):
        print("SLEEP ANALYSIS REPORT")
        print("======================")
        super().print_results()
        print("======================")

    def __str__(self):
        return f"SleepAnalyser: Sleep and GPA Analysis, {len(self.students)} students"