import json
import os

FILE_NAME = "data.json"


def xep_loai(diem_tb):
    if diem_tb < 5:
        return "Yeu"
    elif diem_tb < 7:
        return "Trung Binh"
    elif diem_tb < 8:
        return "Kha"
    else:
        return "Gioi"


def tinh_diem_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(ds):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=4)


def hien_thi(ds):
    if not ds:
        print("Danh sach rong!")
        return

    print("-" * 90)
    print(
        f"{'Ma SV':<10}{'Ten':<25}{'Toan':<10}{'Ly':<10}{'Hoa':<10}{'DTB':<10}{'Xep Loai'}"
    )
    print("-" * 90)

    for sv in ds:
        print(
            f"{sv['ma_sv']:<10}{sv['ten']:<25}"
            f"{sv['toan']:<10}{sv['ly']:<10}{sv['hoa']:<10}"
            f"{sv['diem_tb']:<10}{sv['xep_loai']}"
        )


def nhap_diem(mon):
    while True:
        diem = float(input(f"Nhap diem {mon}: "))
        if 0 <= diem <= 10:
            return diem
        print("Diem phai trong khoang 0-10!")


def them_sinh_vien(ds):
    ma_sv = input("Nhap ma sinh vien: ")

    for sv in ds:
        if sv["ma_sv"] == ma_sv:
            print("Ma sinh vien da ton tai!")
            return

    ten = input("Nhap ten sinh vien: ")
    toan = nhap_diem("Toan")
    ly = nhap_diem("Ly")
    hoa = nhap_diem("Hoa")

    dtb = tinh_diem_tb(toan, ly, hoa)

    sv = {
        "ma_sv": ma_sv,
        "ten": ten,
        "toan": toan,
        "ly": ly,
        "hoa": hoa,
        "diem_tb": dtb,
        "xep_loai": xep_loai(dtb)
    }

    ds.append(sv)
    save_data(ds)
    print("Them sinh vien thanh cong!")


def cap_nhat(ds):
    ma_sv = input("Nhap ma sinh vien can sua: ")

    for sv in ds:
        if sv["ma_sv"] == ma_sv:
            sv["toan"] = nhap_diem("Toan moi")
            sv["ly"] = nhap_diem("Ly moi")
            sv["hoa"] = nhap_diem("Hoa moi")

            sv["diem_tb"] = tinh_diem_tb(
                sv["toan"],
                sv["ly"],
                sv["hoa"]
            )

            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            save_data(ds)
            print("Cap nhat thanh cong!")
            return

    print("Khong tim thay sinh vien!")


def xoa_sinh_vien(ds):
    ma_sv = input("Nhap ma sinh vien can xoa: ")

    for sv in ds:
        if sv["ma_sv"] == ma_sv:
            xac_nhan = input("Ban co chac muon xoa? (y/n): ")

            if xac_nhan.lower() == "y":
                ds.remove(sv)
                save_data(ds)
                print("Da xoa sinh vien!")

            return

    print("Khong tim thay sinh vien!")


def tim_kiem(ds):
    tu_khoa = input("Nhap ten hoac ma SV: ").lower()

    ket_qua = []

    for sv in ds:
        if (tu_khoa in sv["ten"].lower()
                or tu_khoa == sv["ma_sv"].lower()):
            ket_qua.append(sv)

    hien_thi(ket_qua)


def sap_xep(ds):
    print("1. Sap xep theo diem TB giam dan")
    print("2. Sap xep theo ten A-Z")

    chon = input("Chon: ")

    if chon == "1":
        ds.sort(key=lambda x: x["diem_tb"], reverse=True)
    elif chon == "2":
        ds.sort(key=lambda x: x["ten"].lower())

    hien_thi(ds)


def thong_ke(ds):
    thong_ke_hoc_luc = {
        "Gioi": 0,
        "Kha": 0,
        "Trung Binh": 0,
        "Yeu": 0
    }

    for sv in ds:
        thong_ke_hoc_luc[sv["xep_loai"]] += 1

    for loai, so_luong in thong_ke_hoc_luc.items():
        print(f"{loai}: {so_luong}")


def cao_thap_nhat(ds):
    if not ds:
        print("Danh sach rong!")
        return

    max_dtb = max(sv["diem_tb"] for sv in ds)
    min_dtb = min(sv["diem_tb"] for sv in ds)

    print("\nSinh vien co diem TB cao nhat:")
    hien_thi([sv for sv in ds if sv["diem_tb"] == max_dtb])

    print("\nSinh vien co diem TB thap nhat:")
    hien_thi([sv for sv in ds if sv["diem_tb"] == min_dtb])


def phan_loai(ds):
    for sv in ds:
        print(
            f"{sv['ma_sv']} - {sv['ten']} : "
            f"{sv['diem_tb']} -> {sv['xep_loai']}"
        )


def menu():
    ds = load_data()

    while True:
        print("\n===== QUAN LY SINH VIEN =====")
        print("1. Hien thi danh sach")
        print("2. Them sinh vien")
        print("3. Cap nhat sinh vien")
        print("4. Xoa sinh vien")
        print("5. Tim kiem sinh vien")
        print("6. Sap xep danh sach")
        print("7. Thong ke diem TB")
        print("8. Sinh vien cao nhat/thap nhat")
        print("9. Phan loai hoc luc")
        print("10. Thoat")

        chon = input("Nhap lua chon: ")

        if chon == "1":
            hien_thi(ds)
        elif chon == "2":
            them_sinh_vien(ds)
        elif chon == "3":
            cap_nhat(ds)
        elif chon == "4":
            xoa_sinh_vien(ds)
        elif chon == "5":
            tim_kiem(ds)
        elif chon == "6":
            sap_xep(ds)
        elif chon == "7":
            thong_ke(ds)
        elif chon == "8":
            cao_thap_nhat(ds)
        elif chon == "9":
            phan_loai(ds)
        elif chon == "10":
            print("Tam biet!")
            break
        else:
            print("Lua chon khong hop le!")


menu()