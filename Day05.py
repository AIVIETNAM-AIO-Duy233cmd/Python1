score = float(input("Điểm: "))
match score:
    case score if score == 10:
        print("Xuất sắc")
    case score if score < 10 and score >= 9:
        print("Giỏi")
    case score if score < 9 and score >= 8:
        print("Khá")
    case score if score < 8 and score >= 7:
        print("Trung bình khá")
    case score if score < 7 and score >= 6:
        print("Trung bình")
    case score if score < 6 and score >= 5:
        print("Yếu")
    case _:
        print("Kém")
