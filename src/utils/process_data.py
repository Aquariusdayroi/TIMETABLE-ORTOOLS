def process_data():
    data_map = {}

    data_map["classes"] = [
        "10A1", "10A2", "10A3", "10A4",
        "11A1", "11A2", "11A3",
        "12A1", "12A2", "12A3"
    ]

    # Subjects + periods (tiện cho solver)
    data_map["subjects"] = [
        {"id": "Toan", "name": "Toán", "periods_per_week": 4},
        {"id": "Van", "name": "Ngữ văn", "periods_per_week": 4},
        {"id": "Anh", "name": "Tiếng Anh", "periods_per_week": 3},
        {"id": "Ly", "name": "Vật lý", "periods_per_week": 2},
        {"id": "Hoa", "name": "Hóa học", "periods_per_week": 2},
        {"id": "Sinh", "name": "Sinh học", "periods_per_week": 2},
        {"id": "Su", "name": "Lịch sử", "periods_per_week": 1},
        {"id": "Dia", "name": "Địa lý", "periods_per_week": 1},
        {"id": "Tin", "name": "Tin học", "periods_per_week": 1},
        {"id": "GDQP", "name": "GDQP-AN", "periods_per_week": 1},
        {"id": "TD", "name": "Thể dục", "periods_per_week": 1},
    ]

    # Teachers: đã bổ sung GV15..GV22 và sửa subject để khớp assignments
    data_map["teachers"] = [
        {"id": "GV1", "name": "Nguyễn Văn A", "subject": "Toan"},
        {"id": "GV2", "name": "Trần Thị B", "subject": "Toan"},
        {"id": "GV3", "name": "Lê Văn C", "subject": "Van"},
        {"id": "GV4", "name": "Phạm Thị D", "subject": "Van"},
        {"id": "GV5", "name": "Vũ Văn E", "subject": "Anh"},
        {"id": "GV6", "name": "Ngô Thị F", "subject": "Anh"},
        {"id": "GV7", "name": "Hoàng Văn G", "subject": "Ly"},
        {"id": "GV8", "name": "Đinh Thị H", "subject": "Ly"},      # sửa thành Ly
        {"id": "GV9", "name": "Lý Văn I", "subject": "Hoa"},       # sửa thành Hoa
        {"id": "GV10", "name": "Trương Thị J", "subject": "Hoa"},  # sửa thành Hoa
        {"id": "GV11", "name": "Bùi Văn K", "subject": "Sinh"},    # sửa thành Sinh
        {"id": "GV12", "name": "Đoàn Thị L", "subject": "Sinh"},   # sửa thành Sinh
        {"id": "GV13", "name": "Phan Văn M", "subject": "Su"},     # sửa thành Su
        {"id": "GV14", "name": "Nguyễn Thị N", "subject": "Su"},   # sửa thành Su
        {"id": "GV15", "name": "Lê Văn O", "subject": "Dia"},      # mới: Địa lý
        {"id": "GV16", "name": "Phạm Văn P", "subject": "Dia"},    # mới: Địa lý
        {"id": "GV17", "name": "Vũ Thị Q", "subject": "Tin"},      # mới: Tin học
        {"id": "GV18", "name": "Ngô Văn R", "subject": "Tin"},     # mới: Tin học
        {"id": "GV19", "name": "Hoàng Thị S", "subject": "GDQP"},  # mới: GDQP
        {"id": "GV20", "name": "Đinh Văn T", "subject": "GDQP"},   # mới: GDQP
        {"id": "GV21", "name": "Lý Thị U", "subject": "TD"},      # mới: Thể dục
        {"id": "GV22", "name": "Trương Văn V", "subject": "TD"},  # mới: Thể dục
    ]

    # Assignments: mình giữ nguyên nội dung assignments của bạn (nhưng bây giờ tất cả teacher id đều tồn tại và subject khớp)
    data_map["assignments"] = [
        # Toán
        {"class": "10A1", "subject": "Toan", "teacher": "GV1", "periods_per_week": 4},
        {"class": "10A2", "subject": "Toan", "teacher": "GV1", "periods_per_week": 4},
        {"class": "10A3", "subject": "Toan", "teacher": "GV2", "periods_per_week": 4},
        {"class": "10A4", "subject": "Toan", "teacher": "GV2", "periods_per_week": 4},
        {"class": "11A1", "subject": "Toan", "teacher": "GV1", "periods_per_week": 4},
        {"class": "11A2", "subject": "Toan", "teacher": "GV2", "periods_per_week": 4},
        {"class": "11A3", "subject": "Toan", "teacher": "GV2", "periods_per_week": 4},
        {"class": "12A1", "subject": "Toan", "teacher": "GV1", "periods_per_week": 4},
        {"class": "12A2", "subject": "Toan", "teacher": "GV1", "periods_per_week": 4},
        {"class": "12A3", "subject": "Toan", "teacher": "GV2", "periods_per_week": 4},

        # Ngữ văn
        {"class": "10A1", "subject": "Van", "teacher": "GV3", "periods_per_week": 4},
        {"class": "10A2", "subject": "Van", "teacher": "GV3", "periods_per_week": 4},
        {"class": "10A3", "subject": "Van", "teacher": "GV4", "periods_per_week": 4},
        {"class": "10A4", "subject": "Van", "teacher": "GV4", "periods_per_week": 4},
        {"class": "11A1", "subject": "Van", "teacher": "GV3", "periods_per_week": 4},
        {"class": "11A2", "subject": "Van", "teacher": "GV4", "periods_per_week": 4},
        {"class": "11A3", "subject": "Van", "teacher": "GV4", "periods_per_week": 4},
        {"class": "12A1", "subject": "Van", "teacher": "GV3", "periods_per_week": 4},
        {"class": "12A2", "subject": "Van", "teacher": "GV3", "periods_per_week": 4},
        {"class": "12A3", "subject": "Van", "teacher": "GV4", "periods_per_week": 4},

        # Tiếng Anh
        {"class": "10A1", "subject": "Anh", "teacher": "GV5", "periods_per_week": 3},
        {"class": "10A2", "subject": "Anh", "teacher": "GV5", "periods_per_week": 3},
        {"class": "10A3", "subject": "Anh", "teacher": "GV6", "periods_per_week": 3},
        {"class": "10A4", "subject": "Anh", "teacher": "GV6", "periods_per_week": 3},
        {"class": "11A1", "subject": "Anh", "teacher": "GV5", "periods_per_week": 3},
        {"class": "11A2", "subject": "Anh", "teacher": "GV6", "periods_per_week": 3},
        {"class": "11A3", "subject": "Anh", "teacher": "GV6", "periods_per_week": 3},
        {"class": "12A1", "subject": "Anh", "teacher": "GV5", "periods_per_week": 3},
        {"class": "12A2", "subject": "Anh", "teacher": "GV5", "periods_per_week": 3},
        {"class": "12A3", "subject": "Anh", "teacher": "GV6", "periods_per_week": 3},

        # Vật lý
        {"class": "10A1", "subject": "Ly", "teacher": "GV7", "periods_per_week": 2},
        {"class": "10A2", "subject": "Ly", "teacher": "GV7", "periods_per_week": 2},
        {"class": "10A3", "subject": "Ly", "teacher": "GV8", "periods_per_week": 2},
        {"class": "10A4", "subject": "Ly", "teacher": "GV8", "periods_per_week": 2},
        {"class": "11A1", "subject": "Ly", "teacher": "GV7", "periods_per_week": 2},
        {"class": "11A2", "subject": "Ly", "teacher": "GV8", "periods_per_week": 2},
        {"class": "11A3", "subject": "Ly", "teacher": "GV8", "periods_per_week": 2},
        {"class": "12A1", "subject": "Ly", "teacher": "GV7", "periods_per_week": 2},
        {"class": "12A2", "subject": "Ly", "teacher": "GV7", "periods_per_week": 2},
        {"class": "12A3", "subject": "Ly", "teacher": "GV8", "periods_per_week": 2},

        # Hóa học
        {"class": "10A1", "subject": "Hoa", "teacher": "GV9", "periods_per_week": 2},
        {"class": "10A2", "subject": "Hoa", "teacher": "GV9", "periods_per_week": 2},
        {"class": "10A3", "subject": "Hoa", "teacher": "GV10", "periods_per_week": 2},
        {"class": "10A4", "subject": "Hoa", "teacher": "GV10", "periods_per_week": 2},
        {"class": "11A1", "subject": "Hoa", "teacher": "GV9", "periods_per_week": 2},
        {"class": "11A2", "subject": "Hoa", "teacher": "GV10", "periods_per_week": 2},
        {"class": "11A3", "subject": "Hoa", "teacher": "GV10", "periods_per_week": 2},
        {"class": "12A1", "subject": "Hoa", "teacher": "GV9", "periods_per_week": 2},
        {"class": "12A2", "subject": "Hoa", "teacher": "GV9", "periods_per_week": 2},
        {"class": "12A3", "subject": "Hoa", "teacher": "GV10", "periods_per_week": 2},

        # Sinh học
        {"class": "10A1", "subject": "Sinh", "teacher": "GV11", "periods_per_week": 2},
        {"class": "10A2", "subject": "Sinh", "teacher": "GV11", "periods_per_week": 2},
        {"class": "10A3", "subject": "Sinh", "teacher": "GV12", "periods_per_week": 2},
        {"class": "10A4", "subject": "Sinh", "teacher": "GV12", "periods_per_week": 2},
        {"class": "11A1", "subject": "Sinh", "teacher": "GV11", "periods_per_week": 2},
        {"class": "11A2", "subject": "Sinh", "teacher": "GV12", "periods_per_week": 2},
        {"class": "11A3", "subject": "Sinh", "teacher": "GV12", "periods_per_week": 2},
        {"class": "12A1", "subject": "Sinh", "teacher": "GV11", "periods_per_week": 2},
        {"class": "12A2", "subject": "Sinh", "teacher": "GV11", "periods_per_week": 2},
        {"class": "12A3", "subject": "Sinh", "teacher": "GV12", "periods_per_week": 2},

        # Lịch sử
        {"class": "10A1", "subject": "Su", "teacher": "GV13", "periods_per_week": 1},
        {"class": "10A2", "subject": "Su", "teacher": "GV13", "periods_per_week": 1},
        {"class": "10A3", "subject": "Su", "teacher": "GV14", "periods_per_week": 1},
        {"class": "10A4", "subject": "Su", "teacher": "GV14", "periods_per_week": 1},
        {"class": "11A1", "subject": "Su", "teacher": "GV13", "periods_per_week": 1},
        {"class": "11A2", "subject": "Su", "teacher": "GV14", "periods_per_week": 1},
        {"class": "11A3", "subject": "Su", "teacher": "GV14", "periods_per_week": 1},
        {"class": "12A1", "subject": "Su", "teacher": "GV13", "periods_per_week": 1},
        {"class": "12A2", "subject": "Su", "teacher": "GV13", "periods_per_week": 1},
        {"class": "12A3", "subject": "Su", "teacher": "GV14", "periods_per_week": 1},

        # Địa lý
        {"class": "10A1", "subject": "Dia", "teacher": "GV15", "periods_per_week": 1},
        {"class": "10A2", "subject": "Dia", "teacher": "GV15", "periods_per_week": 1},
        {"class": "10A3", "subject": "Dia", "teacher": "GV16", "periods_per_week": 1},
        {"class": "10A4", "subject": "Dia", "teacher": "GV16", "periods_per_week": 1},
        {"class": "11A1", "subject": "Dia", "teacher": "GV15", "periods_per_week": 1},
        {"class": "11A2", "subject": "Dia", "teacher": "GV16", "periods_per_week": 1},
        {"class": "11A3", "subject": "Dia", "teacher": "GV16", "periods_per_week": 1},
        {"class": "12A1", "subject": "Dia", "teacher": "GV15", "periods_per_week": 1},
        {"class": "12A2", "subject": "Dia", "teacher": "GV15", "periods_per_week": 1},
        {"class": "12A3", "subject": "Dia", "teacher": "GV16", "periods_per_week": 1},

        # Tin học
        {"class": "10A1", "subject": "Tin", "teacher": "GV17", "periods_per_week": 1},
        {"class": "10A2", "subject": "Tin", "teacher": "GV17", "periods_per_week": 1},
        {"class": "10A3", "subject": "Tin", "teacher": "GV18", "periods_per_week": 1},
        {"class": "10A4", "subject": "Tin", "teacher": "GV18", "periods_per_week": 1},
        {"class": "11A1", "subject": "Tin", "teacher": "GV17", "periods_per_week": 1},
        {"class": "11A2", "subject": "Tin", "teacher": "GV18", "periods_per_week": 1},
        {"class": "11A3", "subject": "Tin", "teacher": "GV18", "periods_per_week": 1},
        {"class": "12A1", "subject": "Tin", "teacher": "GV17", "periods_per_week": 1},
        {"class": "12A2", "subject": "Tin", "teacher": "GV17", "periods_per_week": 1},
        {"class": "12A3", "subject": "Tin", "teacher": "GV18", "periods_per_week": 1},

        # GDQP
        {"class": "10A1", "subject": "GDQP", "teacher": "GV19", "periods_per_week": 1},
        {"class": "10A2", "subject": "GDQP", "teacher": "GV19", "periods_per_week": 1},
        {"class": "10A3", "subject": "GDQP", "teacher": "GV20", "periods_per_week": 1},
        {"class": "10A4", "subject": "GDQP", "teacher": "GV20", "periods_per_week": 1},
        {"class": "11A1", "subject": "GDQP", "teacher": "GV19", "periods_per_week": 1},
        {"class": "11A2", "subject": "GDQP", "teacher": "GV20", "periods_per_week": 1},
        {"class": "11A3", "subject": "GDQP", "teacher": "GV20", "periods_per_week": 1},
        {"class": "12A1", "subject": "GDQP", "teacher": "GV19", "periods_per_week": 1},
        {"class": "12A2", "subject": "GDQP", "teacher": "GV19", "periods_per_week": 1},
        {"class": "12A3", "subject": "GDQP", "teacher": "GV20", "periods_per_week": 1},

        # Thể dục
        {"class": "10A1", "subject": "TD", "teacher": "GV21", "periods_per_week": 1},
        {"class": "10A2", "subject": "TD", "teacher": "GV21", "periods_per_week": 1},
        {"class": "10A3", "subject": "TD", "teacher": "GV22", "periods_per_week": 1},
        {"class": "10A4", "subject": "TD", "teacher": "GV22", "periods_per_week": 1},
        {"class": "11A1", "subject": "TD", "teacher": "GV21", "periods_per_week": 1},
        {"class": "11A2", "subject": "TD", "teacher": "GV22", "periods_per_week": 1},
        {"class": "11A3", "subject": "TD", "teacher": "GV22", "periods_per_week": 1},
        {"class": "12A1", "subject": "TD", "teacher": "GV21", "periods_per_week": 1},
        {"class": "12A2", "subject": "TD", "teacher": "GV21", "periods_per_week": 1},
        {"class": "12A3", "subject": "TD", "teacher": "GV22", "periods_per_week": 1}
    ]

    # Thông tin khung thời gian (dễ thay đổi)
    data_map["days"] = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    data_map["periods_per_day"] = 6

    return data_map
