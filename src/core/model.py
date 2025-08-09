from ortools.sat.python import cp_model
from src.core.timetable_data import TimetableData
from src.core.constraints import (
    NewAssigmentConstraint,
    NewConflictLessonConstraint,
    NewConflictTeacherConstraint
)
from src.utils.printer import TimetablePartialSolutionPrinter


class TimetableCpModel:
    def __init__(self, data: TimetableData) -> None:
        self.data = data
        self.model = cp_model.CpModel()
        self.solver = cp_model.CpSolver()
        # Danh sách ràng buộc (hard constraints)
        self.constraints = [
            NewAssigmentConstraint,
            NewConflictLessonConstraint,
            NewConflictTeacherConstraint,
        ]

        # Tạo biến timetable (chỉ tạo BoolVar, không thêm ràng buộc ở đây)
        self.timetable = self.data.create_timetable(self.model)
        
        # Áp dụng ràng buộc
        self.apply_constraints()

        # Cấu hình solver
        self.solver.parameters.linearization_level = 0
        self.solver.parameters.enumerate_all_solutions = True

    def apply_constraints(self):
        for constraint_func in self.constraints:
            constraint_func(self.data, self.model, self.timetable)

    def solve(self, solution_limit=1):

        
        solution_printer = TimetablePartialSolutionPrinter(
            self.data,
            self.timetable,                    # timetable biến BoolVar
            solution_limit                      # solution_limit
        )

        self.solver.Solve(self.model, solution_printer)

        print("\nStatistics")
        print(f"  - conflicts      : {self.solver.NumConflicts()}")
        print(f"  - branches       : {self.solver.NumBranches()}")
        print(f"  - wall time      : {self.solver.WallTime()} s")
        print(f"  - solutions found: {solution_printer.get_solution_count()}")
