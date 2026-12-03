
import csv
from pathlib import Path

THU_MUC_GOC = Path(__file__).resolve().parent.parent
DUONG_DAN_CSV = THU_MUC_GOC / "data" / "sinhvien.csv"
DUONG_DAN_BAO_CAO = THU_MUC_GOC / "result" / "baocao.txt"


# Ham doc du lieu sinh vien
def doc_du_lieu(duong_dan=DUONG_DAN_CSV):
    danh_sach = []
    cac_cot = {"ma_sv", "ho_ten", "diem_python", "diem_cSDL"}

    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as tep:
        doc_csv = csv.DictReader(tep)

        if not doc_csv.fieldnames or not cac_cot.issubset(set(doc_csv.fieldnames)):
            raise ValueError("Tep CSV thieu cot bat buoc.")

        for so_dong, dong in enumerate(doc_csv, start=2):
            ma_sv = (dong.get("ma_sv") or "").strip()
            ho_ten = (dong.get("ho_ten") or "").strip()

            if not ma_sv or not ho_ten:
                raise ValueError(f"Dong {so_dong}: Thieu ma SV hoac ho ten.")

            try:
                diem_python = float(dong["diem_python"])
                diem_csdl = float(dong["diem_cSDL"])
            except (TypeError, ValueError):
                raise ValueError(f"Dong {so_dong}: Diem khong hop le.")

            if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                raise ValueError(f"Dong {so_dong}: Diem phai tu 0 den 10.")

            danh_sach.append({
                "ma_sv": ma_sv,
                "ho_ten": ho_ten,
                "diem_python": diem_python,
                "diem_cSDL": diem_csdl
            })

    return danh_sach


# Ham tinh diem trung binh
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (float(diem_python) + float(diem_csdl)) / 2


# Ham xep loai
def xep_loai(diem_trung_binh):
    diem = float(diem_trung_binh)

    if diem >= 8.0:
        return "Gioi"
    elif diem >= 6.5:
        return "Kha"
    elif diem >= 5.0:
        return "Trung binh"
    return "Yeu"


# Ham tao bao cao
def tao_noi_dung_bao_cao(danh_sach):
    if not danh_sach:
        return "BAO CAO THONG KE\nTong so sinh vien: 0\nKhong co du lieu."

    ket_qua = []
    for sv in danh_sach:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"], sv["diem_cSDL"]
        )
        ket_qua.append((sv, diem_tb))

    diem_cao_nhat = max(diem for _, diem in ket_qua)
    sinh_vien_cao_nhat = [
        sv for sv, diem in ket_qua if diem == diem_cao_nhat
    ]

    dong = [
        "BAO CAO THONG KE DIEM HOC TAP",
        f"Tong so sinh vien: {len(danh_sach)}",
        f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}",
        "Sinh vien dat ket qua cao nhat:"
    ]

    for sv in sinh_vien_cao_nhat:
        dong.append(
            f"- {sv['ma_sv']} - {sv['ho_ten']} "
            f"(Diem TB: {diem_cao_nhat:.2f})"
        )

    return "\n".join(dong) + "\n"


# Ham ghi bao cao ra tep
def ghi_bao_cao(danh_sach, duong_dan=DUONG_DAN_BAO_CAO):
    duong_dan = Path(duong_dan)
    duong_dan.parent.mkdir(parents=True, exist_ok=True)

    noi_dung = tao_noi_dung_bao_cao(danh_sach)
    duong_dan.write_text(noi_dung, encoding="utf-8")

    return noi_dung


# Chuong trinh chinh
def main():
    try:
        danh_sach = doc_du_lieu()

        if not danh_sach:
            print("Tep CSV chua co sinh vien nao.")
            ghi_bao_cao(danh_sach)
            return

        print("=" * 88)
        print(f"{'Ma SV':<10}{'Ho ten':<20}"
              f"{'Diem Python':>13}{'Diem CSDL':>12}"
              f"{'Diem TB':>10}{'Xep loai':>15}")
        print("-" * 88)

        for sv in danh_sach:
            diem_tb = tinh_diem_trung_binh(
                sv["diem_python"], sv["diem_cSDL"]
            )

            print(
                f"{sv['ma_sv']:<10}{sv['ho_ten']:<20}"
                f"{sv['diem_python']:>13.2f}"
                f"{sv['diem_cSDL']:>12.2f}"
                f"{diem_tb:>10.2f}"
                f"{xep_loai(diem_tb):>15}"
            )

        diem_cao_nhat = max(
            tinh_diem_trung_binh(sv["diem_python"], sv["diem_cSDL"])
            for sv in danh_sach
        )

        print("\nSinh vien co diem trung binh cao nhat:")
        for sv in danh_sach:
            diem_tb = tinh_diem_trung_binh(
                sv["diem_python"], sv["diem_cSDL"]
            )
            if diem_tb == diem_cao_nhat:
                print(f"- {sv['ma_sv']} - {sv['ho_ten']}: {diem_tb:.2f}")

        ghi_bao_cao(danh_sach)
        print("\nDa luu bao cao vao result/baocao.txt")

    except FileNotFoundError:
        print("Loi: Khong tim thay tep du lieu sinh vien.csv.")
    except (ValueError, OSError) as loi:
        print(f"Loi du lieu hoac tep: {loi}")


if __name__ == "__main__":
    main()
