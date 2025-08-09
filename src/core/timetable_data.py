from ortools.sat.python import cp_model
from src.utils.process_data import process_data

class TimetableData:
    hours_per_week = 30  # Giả định: 30 tiết / tuần

    def __init__(self) -> None:
        self.data_map = process_data()
        

        self.data_map['lectures'] = list(range(self.hours_per_week))

        # length
        self.num_lectures =  len(self.data_map['lectures'])
        self.num_subjects = len(self.data_map['subjects'])
        self.num_teachers = len(self.data_map['teachers'])
        self.num_classes = len(self.data_map['classes'])
        self.num_assignments = len(self.data_map["assignments"])

    def create_timetable(self, model: cp_model.CpModel):
        """
        Tạo biến BoolVar cho mọi kết hợp (class, subject, teacher, lecture)
        nhưng KHÔNG thêm ràng buộc.
        """

        timetable = {}
        
        
        for asignment in self.data_map["assignments"]:
            c = asignment['class']
            s = asignment['subject']
            t = asignment['teacher']
            for l in range(self.num_lectures):
                timetable[(c, s, t, l)] = model.NewBoolVar(
                    f"c{c}_s{s}_t{t}_lecture{l}"
                )
        return timetable