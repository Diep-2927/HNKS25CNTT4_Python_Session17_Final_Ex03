import itertools

def input_team() -> list:
    print("--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    if not raw_input.strip():
        print("Mã lỗi: Danh sách nhập vào không được để trống.")
        return []

    temp_list = [team.strip().upper() for team in raw_input.split(",")]
    cleaned_list = []
    for team in temp_list:
        if team and team not in cleaned_list:
            cleaned_list.append(team)

    print(f"Đã ghi nhận {len(cleaned_list)} đội: {cleaned_list}")
    return cleaned_list


def create_a_match_schedule(teams_list: list) -> list:
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []

    matches = list(itertools.combinations(teams_list, 2))
    schedule = [f"{match[0]} vs {match[1]}" for match in matches]

    for index, match_str in enumerate(schedule, 1):
        print(f"{index}. {match_str}")

    print(f"Tổng số trận đấu: {len(schedule)} trận.")
    return schedule


def generate_code(match_schedule: list) -> None:
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    for index, match_str in enumerate(match_schedule, 1):
        team_a, team_b = match_str.split(" vs ")
        code_a = f"{team_a[:3]:_<3}"
        code_b = f"{team_b[:3]:_<3}"
        match_id = f"M{index:02d}-{code_a}-{code_b}"
        print(f"Trận {index} ({match_str}) -> ID: {match_id}")


def main():
    teams_list = []
    match_schedule = []

    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                teams_list = input_team()
            case "2":
                match_schedule = create_a_match_schedule(teams_list)
            case "3":
                generate_code(match_schedule)
            case "4":
                print("Hệ thống đã đóng. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

main()