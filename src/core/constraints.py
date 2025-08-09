from ortools.sat.python import cp_model
from src.core.timetable_data import TimetableData

# '''
# AddAtMostOne: Chọn nhiều nhất 1 biến trong danh sách là True.
# AddExactlyOne: Chọn đúng 1 biến trong danh sách là True.
# AddAtLeastOne: Chọn ít nhất 1 biến trong danh sách là True.
# AddAllDifferent: Tất cả các biến trong danh sách phải khác nhau.
# Add: Thêm một ràng buộc tùy chỉnh.
# AddImplication: Nếu biến A là True thì biến B cũng phải là True.
# '''

def NewAssigmentConstraint(data: TimetableData, model: cp_model.CpModel, timetable):
    """Mỗi lớp phải học đủ số tiết theo phân công."""
    for assignment in data.data_map["assignments"]:
        c = assignment['class']
        s = assignment['subject']
        t = assignment['teacher']
        required_periods = assignment["periods_per_week"]

        # Tổng số tiết của (lớp, môn, giáo viên) trong tuần
        total_periods = sum([timetable[(c, s, t, l)] for l in range(data.num_lectures)])

        model.Add(total_periods == required_periods)


def NewConflictLessonConstraint(data: TimetableData, model: cp_model.CpModel, timetable):
    """Giáo viên không được dạy 2 lớp khác nhau trong cùng một tiết."""
    for c in data.data_map["classes"]:
        for l in range(data.num_lectures): 
            model.AddAtMostOne(
                [timetable[(cc, s, t, l)] for (cc, s, t, ll) in timetable if cc == c and ll == l]
            )

def NewConflictTeacherConstraint(data: TimetableData, model: cp_model.CpModel, timetable):
    """Giáo viên không được dạy 2 lớp khác nhau trong cùng một tiết."""
    for tempt in data.data_map["teachers"]:
        t = tempt['id']
        for l in range(data.num_lectures):
            model.AddAtMostOne(
                [timetable[(c, s, t, l)] for (c, s, tt, ll) in timetable if tt == t and ll == l]
            )


def NewBreakLessonConstraint(data: TimetableData, model: cp_model.CpModel, timetable):
    """
    Không để có một tiết trống nằm giữa hai tiết học trong cùng một lớp.
    Ví dụ: Học - Trống - Học => Không cho phép.
    """
    for c in data.data_map["classes"]:
        for l in range(1, data.num_lectures - 1):
            if l%5 == 4 or l%5 ==0 :
                continue  # Bỏ qua tiết đầu và tiết cuối cùng
            # Tiết trước
            prev_period = [timetable[(cc, s, t, l-1)]
                           for (cc, s, t, ll) in timetable.keys()
                           if cc == c and ll == l-1]
            # Tiết hiện tại
            curr_period = [timetable[(cc, s, t, l)]
                           for (cc, s, t, ll) in timetable.keys()
                           if cc == c and ll == l]
            # Tiết sau
            next_period = [timetable[(cc, s, t, l+1)]
                           for (cc, s, t, ll) in timetable.keys()
                           if cc == c and ll == l+1]

            if prev_period and curr_period and next_period:
                model.AddBoolOr([
                    model.NewBoolOr(prev_period).Not(),  # Tiết trước trống
                    model.NewBoolOr(curr_period),  # Tiết hiện tại có học
                    model.NewBoolOr(next_period).Not()  # Tiết sau trống
                ])
