from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill


def build_workbook() -> Workbook:
    wb = Workbook()
    ws = wb.active
    ws.title = "3교대근무표"

    ws["A1"] = "직원 5명 3교대 근무표"
    ws["A1"].font = Font(size=14, bold=True)

    ws["A2"] = "연도"
    ws["B2"] = date.today().year
    ws["C2"] = "월"
    ws["D2"] = date.today().month
    ws["E2"] = "시작 오프셋"
    ws["F2"] = 0
    ws["G2"] = "※ 오프셋(0~4) 변경 시 순번 이동"

    headers = ["날짜", "요일", "주간", "저녁", "야간", "휴무1", "휴무2"]
    for idx, header in enumerate(headers, start=1):
        cell = ws.cell(row=4, column=idx, value=header)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4F81BD")
        cell.alignment = Alignment(horizontal="center", vertical="center")

    for row in range(5, 36):
        ws[f"A{row}"] = (
            f'=IF(ROW()-4<=DAY(EOMONTH(DATE($B$2,$D$2,1),0)),'
            f'DATE($B$2,$D$2,ROW()-4),"")'
        )
        ws[f"B{row}"] = f'=IF($A{row}="","",TEXT($A{row},"aaa"))'
        ws[f"C{row}"] = (
            f'=IF($A{row}="","",INDEX(직원목록!$A$2:$A$6,MOD(ROW()-5+$F$2,5)+1))'
        )
        ws[f"D{row}"] = (
            f'=IF($A{row}="","",INDEX(직원목록!$A$2:$A$6,MOD(ROW()-4+$F$2,5)+1))'
        )
        ws[f"E{row}"] = (
            f'=IF($A{row}="","",INDEX(직원목록!$A$2:$A$6,MOD(ROW()-3+$F$2,5)+1))'
        )
        ws[f"F{row}"] = (
            f'=IF($A{row}="","",INDEX(직원목록!$A$2:$A$6,MOD(ROW()-2+$F$2,5)+1))'
        )
        ws[f"G{row}"] = (
            f'=IF($A{row}="","",INDEX(직원목록!$A$2:$A$6,MOD(ROW()-1+$F$2,5)+1))'
        )

        ws[f"A{row}"].number_format = "yyyy-mm-dd"
        ws[f"A{row}"].alignment = Alignment(horizontal="center")
        ws[f"B{row}"].alignment = Alignment(horizontal="center")
        for col in "CDEFG":
            ws[f"{col}{row}"].alignment = Alignment(horizontal="center")

    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 8
    for col in "CDEFG":
        ws.column_dimensions[col].width = 12

    ws.freeze_panes = "A5"

    staff_ws = wb.create_sheet("직원목록")
    staff_ws["A1"] = "직원명 (수정 가능)"
    staff_ws["A1"].font = Font(bold=True)
    for idx in range(1, 6):
        staff_ws[f"A{idx + 1}"] = f"직원{idx}"
    staff_ws.column_dimensions["A"].width = 20

    summary_ws = wb.create_sheet("근무집계")
    summary_ws["A1"] = "직원별 근무일 집계"
    summary_ws["A1"].font = Font(size=13, bold=True)
    summary_ws["A3"] = "직원"
    summary_ws["B3"] = "주간"
    summary_ws["C3"] = "저녁"
    summary_ws["D3"] = "야간"
    summary_ws["E3"] = "휴무"
    summary_ws["F3"] = "총근무"

    for cell in ("A3", "B3", "C3", "D3", "E3", "F3"):
        summary_ws[cell].font = Font(bold=True, color="FFFFFF")
        summary_ws[cell].fill = PatternFill("solid", fgColor="8064A2")
        summary_ws[cell].alignment = Alignment(horizontal="center")

    for row in range(4, 9):
        summary_ws[f"A{row}"] = f"=직원목록!A{row-2}"
        summary_ws[f"B{row}"] = f'=COUNTIF(3교대근무표!$C$5:$C$35,A{row})'
        summary_ws[f"C{row}"] = f'=COUNTIF(3교대근무표!$D$5:$D$35,A{row})'
        summary_ws[f"D{row}"] = f'=COUNTIF(3교대근무표!$E$5:$E$35,A{row})'
        summary_ws[f"E{row}"] = (
            f'=COUNTIF(3교대근무표!$F$5:$F$35,A{row})+'
            f'COUNTIF(3교대근무표!$G$5:$G$35,A{row})'
        )
        summary_ws[f"F{row}"] = f"=B{row}+C{row}+D{row}"
        for col in "ABCDEF":
            summary_ws[f"{col}{row}"].alignment = Alignment(horizontal="center")

    for col, width in {"A": 15, "B": 10, "C": 10, "D": 10, "E": 10, "F": 10}.items():
        summary_ws.column_dimensions[col].width = width

    return wb


if __name__ == "__main__":
    workbook = build_workbook()
    output_path = "직원5명_3교대_근무표.xlsx"
    workbook.save(output_path)
    print(f"생성 완료: {output_path}")
