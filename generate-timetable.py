from src.core.timetable_data import TimetableData
from src.core.model import TimetableCpModel
import sys

def main():
    
    data = TimetableData()

    # In thông tin thống kê cơ bản
    
    print(f"Number of teachers: {data.num_teachers}")
    print(f"Number of classes: {data.num_classes}")
    print(f"Number of subjects: {data.num_subjects}")
    print(f"Number of lectures: {data.num_lectures}")



    model = TimetableCpModel(data)
    
    model.solve()

if __name__ == "__main__":
    main()
