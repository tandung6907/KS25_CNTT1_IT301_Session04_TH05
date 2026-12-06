"""Chương trình menu dòng lệnh lịch sử ví ZaloPay. Chạy: python main.py"""
from vi_dien_tu import (
    RECURSION_SAFE,
    add_tx,
    balance,
    benchmark,
    largest_spend,
    make_big_txs,
    make_txs,
    money,
    recursion_fails,
)

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


# --- Phần hoàn thiện: chức năng và vòng lặp menu ---
def summary(txs):
    """Chức năng 1: in "Số dư: <tiền> (tính bằng <cách>, <n> giao dịch)" và khoản chi lớn nhất."""
    amount, method = balance(txs)
    print(f"Số dư: {money(amount)} (tính bằng {method}, {len(txs)} giao dịch)")

    if len(txs) <= RECURSION_SAFE:
        tx = largest_spend(txs)
        if tx is None:
            print("Khoản chi lớn nhất: Không có")
        else:
            print(f"Khoản chi lớn nhất: {tx[0]} {money(tx[2])}")


def benchmark_menu():
    """Chức năng 4: bảng thời gian với n = 200, 400, 800 và kết quả thử đệ quy với 5.000 giao dịch."""
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for n, recursive_ms, loop_ms in benchmark(SIZES):
        print(f"{n} | {recursive_ms:.3f} | {loop_ms:.3f}")

    result = "gặp RecursionError" if recursion_fails(5000) else "chạy được"
    print(f"Đệ quy với 5000 giao dịch: {result}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    txs = make_txs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Đã đăng xuất ví. Tạm biệt!")
            return

        if choice == "1":
            summary(txs)
        elif choice == "2":
            try:
                kind_text = input("Loại (NAP/CHI): ")
                amount_text = input("Số tiền (đồng): ")
                tx = add_tx(txs, kind_text, amount_text)
                print(f"Đã ghi {tx[0]}. Số dư: {money(balance(txs)[0])}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Đã đăng xuất ví. Tạm biệt!")
                return
        elif choice == "3":
            # Nạp bộ dữ liệu mẫu cùng 20.000 giao dịch giả lập cho bài đo lịch sử dài.
            txs = make_txs() + make_big_txs(20000)
            print(f"Đã nạp lịch sử {len(txs)} giao dịch.")
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã đăng xuất ví. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
