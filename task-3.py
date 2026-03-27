class StudentMarksManager:

    def __init__(self):
        self.students = {}

    def add_student(self, sid, name, marks):
        total = sum(marks.values())
        percent = total / len(marks)

        if percent >= 90:
            grade = "A"
        elif percent >= 75:
            grade = "B"
        elif percent >= 60:
            grade = "C"
        elif percent >= 40:
            grade = "D"
        else:
            grade = "F"

        self.students[sid] = {
            "name": name,
            "total": total,
            "percentage": percent,
            "grade": grade
        }

    def get_total(self, student):
        return student["total"]

    def find_topper(self):
        topper = max(self.students.values(), key=self.get_total)
        return topper

    def sort_by_total(self):
        return sorted(self.students.values(), key=self.get_total, reverse=True)

    def display_results(self):
        print("\nSTUDENT RESULTS")
        print("-" * 45)
        print(f"{'Name':12} {'Total':8} {'Percent':10} {'Grade'}")

        for s in self.students.values():
            print(f"{s['name']:12} {s['total']:8} {s['percentage']:.2f}%   {s['grade']}")\

"\n---------------------------------------------------------"
manager = StudentMarksManager()

manager.add_student(101, "Arun",  {"Maths": 90, "Science": 95, "English": 98})
manager.add_student(102, "Priya", {"Maths": 95, "Science": 92, "English": 90})
manager.add_student(103, "Kumar", {"Maths": 70, "Science": 65, "English": 60})

manager.display_results()

topper = manager.find_topper()
print("\nTopper:", topper["name"], "-", topper["total"])

print("\nSorted by Total Marks:")
for s in manager.sort_by_total():
    print(s["name"], "-", s["total"])
