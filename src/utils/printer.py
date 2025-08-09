from ortools.sat.python import cp_model
from tabulate import tabulate
# from src.core.timetable_data import TimetableData


class TimetablePartialSolutionPrinter(cp_model.CpSolverSolutionCallback):
    def __init__(self, data, timetable, solution_limit):
        cp_model.CpSolverSolutionCallback.__init__(self)
        self.timetable = timetable
        self.solution_count = 0
        self.solution_limit = solution_limit
        self.data_map = data.data_map
        self.num_classes = data.num_classes
        self.num_subjects = data.num_subjects
        self.num_teachers = data.num_teachers
        self.num_lectures = data.num_lectures

    def on_solution_callback(self):        
        self.solution_count += 1
        print(f"\n===== Solution {self.solution_count} =====")

        # Tạo bảng: mỗi hàng = tiết, mỗi cột = lớp
        timetable_data = {
                c: ["" for _ in range(self.num_lectures)]
                for c in self.data_map["classes"]
        }
        
        for l in range(self.num_lectures):
            for assignment in self.data_map["assignments"]:
                c = assignment['class']
                s = assignment['subject']
                t = assignment['teacher']
                if self.Value(self.timetable[(c, s, t, l)]):
                    timetable_data[c][l] = f"{s} ({t})"
        
        table_data = []
        for l in range(self.num_lectures):
            row = [timetable_data[c][l] for c in self.data_map["classes"]]
            table_data.append(row)

        headers = self.data_map["classes"]
        showindex = [f"Tiết {l+1}" for l in range(self.num_lectures)]

        print(tabulate(table_data, headers=headers, showindex=showindex, tablefmt="grid"))

        if self.solution_count >= self.solution_limit:
            print(f"Stop search after {self.solution_limit} solutions")
            self.StopSearch()
    
    def get_solution_count(self):
        return self.solution_count