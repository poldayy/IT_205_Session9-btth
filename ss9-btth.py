# sum() dùng để tính tổng doanh thu
# max() dùng để tìm doanh thu lớn nhất
# min() dùng để tìm doanh thu nhỏ nhất
# index() dùng để tìm vị trí của phần tử
# append() dùng để thêm phần tử vào cuối danh sách
# try-except dùng để xử lý trường hợp người dùng nhập chữ thay vì số

branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

target_achieved = [
    True,
    True,
    False,
    True,
    False
]

is_running = True

while is_running:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém")
    print("4. Thoát chương trình")
    print("================================================")

    try:
        choice = int(input("Nhập lựa chọn của bạn (1-4): "))

        if choice == 1:
            print("\n===== BÁO CÁO DOANH THU =====")

            for i in range(len(branch_names)):
                if target_achieved[i]:
                    status = "Đạt"
                else:
                    status = "Không Đạt"

                print(
                    f"{branch_names[i]} | "
                    f"{daily_revenues[i]} VNĐ | "
                    f"{status}"
                )

            print("-" * 50)
            print("Tổng doanh thu:", sum(daily_revenues), "VNĐ")

        elif choice == 2:
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            print("\n===== THỐNG KÊ DOANH THU =====")
            print("Chi nhánh doanh thu cao nhất:")
            print(branch_names[max_index], "-", max_revenue, "VNĐ")

            print("\nChi nhánh doanh thu thấp nhất:")
            print(branch_names[min_index], "-", min_revenue, "VNĐ")

        elif choice == 3:
            failed_branches = []

            for i in range(len(target_achieved)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])

            print("\nDanh sách cơ sở không đạt chỉ tiêu:")
            print(failed_branches)

        elif choice == 4:
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        else:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")

    except ValueError:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")