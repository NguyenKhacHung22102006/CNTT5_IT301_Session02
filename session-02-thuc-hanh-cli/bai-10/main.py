"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    try:
        count = int(input("Số người: ").strip())
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    if count <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    ranked = top_fast(players, count)
    for index, player in enumerate(ranked, start=1):
        print(f"{index}. {player[0]} - {player[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")
    try:
        player = apply_match(players, name, delta_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    rank = rank_fast(players, player[0])
    print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")


def rank_menu(players):
    """Chức năng 3: tra cứu và in hạng người chơi hoặc thông báo không tìm thấy."""
    name = input("Tên người chơi: ")
    player = find_player(players, name)
    if player is None:
        print(f"Không có người chơi {name.strip()}")
        return

    rank = rank_fast(players, name)
    print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    print("n | bản cũ (ms) | bản mới (ms)")
    previous_slow = None
    previous_fast = None
    for size, slow_ms, fast_ms in benchmark(SIZES):
        slow_text = f"{slow_ms:.1f}"
        fast_text = f"{fast_ms:.2f}"
        if previous_slow is not None:
            slow_text += f" (x{slow_ms / previous_slow:.1f})"
            fast_text += f" (x{fast_ms / previous_fast:.1f})"
        print(f"{size} | {slow_text} | {fast_text}")
        previous_slow = slow_ms
        previous_fast = fast_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            rank_menu(players)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
