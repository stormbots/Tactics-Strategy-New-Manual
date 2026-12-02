"""Rebuild the offline feature valuation worksheet. Requires openpyxl 3.1."""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'resources/templates/feature-valuation.xlsx'
FEATURE_COUNT = 40
GOALS = (
    ('Scoring output', 'Expected direct match points per robot', 1, 10),
    ('Speed', 'Seconds for the same loaded route', -1, 2),
    ('Maneuverability', 'Required routes completed within target (%)', 1, 20),
    ('Defense resilience', 'Assigned tasks completed under pressure (%)', 1, 20),
    ('Reliability', 'Attempts completed without fault (%)', 1, 20),
)

NAVY = '172B4D'
MUTED = '4B5F76'
INPUT = 'EAF2FA'
COMPUTED = 'EDF2F7'
WHITE = 'FFFFFF'


def configure(sheet, title, note, widths):
    sheet.sheet_view.showGridLines = False
    sheet.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(widths))
    sheet['A1'] = title
    sheet['A1'].font = Font(size=17, bold=True, color=NAVY)
    sheet.row_dimensions[1].height = 27
    sheet.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(widths))
    sheet['A2'] = note
    sheet['A2'].font = Font(color=MUTED)
    sheet['A2'].alignment = Alignment(wrap_text=True, vertical='center')
    sheet.row_dimensions[2].height = 36
    for index, width in enumerate(widths, 1):
        sheet.column_dimensions[get_column_letter(index)].width = width


def headers(sheet, row, labels):
    for column, label in enumerate(labels, 1):
        cell = sheet.cell(row, column, label)
        cell.fill = PatternFill('solid', fgColor=NAVY)
        cell.font = Font(color=WHITE, bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical='center')
    sheet.row_dimensions[row].height = 33


def format_cells(sheet, cell_range, fill):
    for row in sheet[cell_range]:
        for cell in row:
            cell.fill = PatternFill('solid', fgColor=fill)
            cell.font = Font(color=NAVY)
            cell.alignment = Alignment(wrap_text=True, vertical='center')


def choices(sheet, cell_range, labels):
    validation = DataValidation(type='list', formula1='"' + ','.join(labels) + '"',
                                allow_blank=True, showErrorMessage=True,
                                errorTitle='Choose a listed value',
                                error='Use the options in the drop-down list.')
    sheet.add_data_validation(validation)
    validation.add(cell_range)


def make_setup(book):
    sheet = book.active
    sheet.title = 'Setup'
    configure(sheet, 'Skyview Robotics | Feature valuation',
              'Blue cells are inputs. Gray cells are calculated. Values on this sheet are unapproved REBUILT examples.',
              [27, 46, 16, 18, 53, 18])
    labels = ('Team', 'Season phase', 'Role', 'Reference concept',
              'Test conditions', 'Manual revision / source', 'Approval log')
    values = ('2811', 'Early season', 'Scoring robot', '2026 REBUILT baseline FUEL loop',
              'Two legal 25-second active shifts. Same access and partners.',
              '2026 REBUILT TU22, pp. 44–47. Example only.',
              'Record review date and source links here.')
    for row, (label, value) in enumerate(zip(labels, values), 4):
        sheet.cell(row, 1, label).font = Font(bold=True, color=NAVY)
        sheet.merge_cells(start_row=row, start_column=2, end_row=row, end_column=6)
        sheet.cell(row, 2, value)
        format_cells(sheet, f'B{row}:B{row}', INPUT)
        sheet.row_dimensions[row].height = 23
    choices(sheet, 'B4', ['2811', '9567'])
    choices(sheet, 'B5', ['Early season', 'Late season'])
    headers(sheet, 12, ('Dashboard goal', 'Metric and units', 'Direction (+1 / −1)', 'Units per 10 points',
                        'Benchmark rationale / source', 'Jeff review'))
    for row, (name, metric, direction, benchmark) in enumerate(GOALS, 13):
        for col, value in enumerate((name, metric, direction, benchmark,
                                    'Illustrative benchmark. Replace with an agreed target.', 'Pending'), 1):
            sheet.cell(row, col, value)
        sheet.row_dimensions[row].height = 35
    format_cells(sheet, 'A13:A17', COMPUTED)
    format_cells(sheet, 'B13:F17', INPUT)
    choices(sheet, 'F13:F17', ['Pending', 'Approved'])
    sheet.merge_cells('A19:F19')
    sheet['A19'] = 'Workflow: Set the baselines here, add the feature on Features, then enter its five comparisons on Values.'
    sheet.merge_cells('A20:F20')
    sheet['A20'] = 'Clear approvals if a reviewed input, reference concept, or source revision changes.'
    sheet['A19'].font = sheet['A20'].font = Font(color=MUTED)
    sheet.freeze_panes = 'B13'


def make_features(book):
    sheet = book.create_sheet('Features')
    last = 4 + FEATURE_COUNT
    configure(sheet, 'Feature catalog | Dashboard handoff',
              'Use one row per feature or bundle. Enter effort in person-hours. Filter Values by feature ID to complete its five scores.',
              [13, 36, 44, 16, 15, 15, 16, 15, 16, 22, 16, 16, 16, 17, 16, 23])
    headers(sheet, 4, ('Feature ID', 'Feature or bundle', 'Citation / conditions / dependencies / conflicts',
                        'Priority', 'Design hours', 'Build hours', 'Integration hours', 'Validation hours',
                        'Total hours', 'Feasibility', 'Jeff review', 'Scoring', 'Speed', 'Maneuverability',
                        'Defense resilience', 'Reliability'))
    sheet['Q4'] = 'Dashboard status'
    sheet.column_dimensions['Q'].width = 25
    sheet['Q4'].font = Font(color=WHITE, bold=True)
    sheet['Q4'].fill = PatternFill('solid', fgColor=NAVY)
    sheet['Q4'].alignment = Alignment(vertical='center')
    for offset in range(FEATURE_COUNT):
        row = 5 + offset
        first_value = 5 + offset * len(GOALS)
        last_value = first_value + len(GOALS) - 1
        sheet[f'A{row}'] = f'F{offset + 1:02}'
        sheet[f'I{row}'] = (
            f'=IF(AND(COUNT(E{row}:H{row})=4,MIN(E{row}:H{row})>=0,'
            f'MOD(SUM(E{row}:H{row}),1)=0,SUM(E{row}:H{row})<=10000),SUM(E{row}:H{row}),"")'
        )
        for col in range(12, 17):
            value_row = first_value + col - 12
            sheet.cell(row, col, f'=IF(ISNUMBER(Values!L{value_row}),Values!L{value_row},"")')
        ready = (f'AND(C{row}<>"",D{row}<>"",ISNUMBER(I{row}),J{row}="Clear",K{row}="Approved",'
                 f'COUNTA(Setup!B4:B10)=7,COUNTIF(Values!P{first_value}:P{last_value},"Reviewed")=5)')
        sheet[f'Q{row}'] = f'=IF(B{row}="","",IF({ready},"Ready for dashboard","Draft"))'
        sheet.row_dimensions[row].height = 34
    for cell, value in {
        'B5': 'EXAMPLE: Revised FUEL loop', 'C5': 'TU22 pp. 44–45, 47. Bundle includes intake, storage, and feed. Illustrative only.',
        'D5': 'Should', 'E5': 10, 'F5': 8, 'G5': 4, 'H5': 2, 'J5': 'Open', 'K5': 'Pending',
    }.items():
        sheet[cell] = value
    format_cells(sheet, f'A5:A{last}', COMPUTED)
    format_cells(sheet, f'B5:H{last}', INPUT)
    format_cells(sheet, f'I5:I{last}', COMPUTED)
    format_cells(sheet, f'J5:K{last}', INPUT)
    format_cells(sheet, f'L5:Q{last}', COMPUTED)
    choices(sheet, f'D5:D{last}', ['Must','Should','Could','Won’t'])
    choices(sheet, f'J5:J{last}', ['Clear','Open','Blocked'])
    choices(sheet, f'K5:K{last}', ['Pending','Approved'])
    sheet.freeze_panes = 'C5'
    sheet.auto_filter.ref = f'A4:Q{last}'
    sheet['I4'].comment = Comment('Enter all four effort estimates, including any zeroes. The total must be a whole number for the dashboard.', 'Skyview')


def make_values(book):
    sheet = book.create_sheet('Values')
    count = FEATURE_COUNT * len(GOALS)
    last = 4 + count
    configure(sheet, 'Feature comparisons | One row per goal',
              'Filter by feature ID. Use the same units and conditions with and without the feature. Unknowns stay blank.',
              [13, 36, 23, 26, 16, 16, 16, 16, 55, 16, 17, 16, 14, 14, 13, 20])
    headers(sheet, 4, ('Feature ID','Feature','Goal','Evidence class','Without feature',
                        'With feature','With low','With high','Evidence / assumptions / overlap',
                        'Jeff review','Raw points','Dashboard points','Low points','High points','Clipped?','Status'))
    for offset in range(count):
        row = 5 + offset
        feature_row = 5 + offset // len(GOALS)
        goal_row = 13 + offset % len(GOALS)
        direction, benchmark = f'Setup!C{goal_row}', f'Setup!D{goal_row}'
        valid_goal = (f'AND(Setup!B{goal_row}<>"",OR({direction}=1,{direction}=-1),'
                      f'ISNUMBER({benchmark}),{benchmark}>0,Setup!E{goal_row}<>"")')
        valid_input = (f'AND(OR(D{row}="Estimate",D{row}="Measured"),COUNT(E{row}:H{row})=4,'
                       f'G{row}<=F{row},F{row}<=H{row},I{row}<>"",{valid_goal})')

        def scaled(col):
            return f'10*{direction}*({col}{row}-E{row})/{benchmark}'

        def clipped(value):
            return f'ROUND(MAX(-20,MIN(20,{value})),0)'

        sheet[f'A{row}'] = f'=Features!A{feature_row}'
        sheet[f'B{row}'] = f'=IF(Features!B{feature_row}="","",Features!B{feature_row})'
        sheet[f'C{row}'] = f'=Setup!A{goal_row}'
        zero = f'AND(D{row}="No independent effect",I{row}<>"",{valid_goal})'
        sheet[f'K{row}'] = f'=IF(B{row}="","",IF({zero},0,IF({valid_input},{scaled("F")},"")))'
        sheet[f'L{row}'] = f'=IF(ISNUMBER(K{row}),{clipped(f"K{row}")},"")'
        for col, reducer in [('M','MIN'),('N','MAX')]:
            endpoint = clipped(f'{reducer}({scaled("G")},{scaled("H")})')
            sheet[f'{col}{row}'] = f'=IF(ISNUMBER(K{row}),IF(D{row}="No independent effect",0,{endpoint}),"")'
        sheet[f'O{row}'] = (
            f'=IF(ISNUMBER(K{row}),IF(D{row}="No independent effect","",'
            f'IF(MAX(ABS({scaled("G")}),ABS({scaled("H")}))>20,"Yes","")),"")'
        )
        sheet[f'P{row}'] = (
            f'=IF(B{row}="","",IF(NOT(ISNUMBER(L{row})),"Needs inputs",'
            f'IF(AND(J{row}="Approved",Setup!F{goal_row}="Approved"),"Reviewed","Review pending")))'
        )
        sheet.row_dimensions[row].height = 30
    for cell, value in {
        'D5': 'Estimate', 'E5': 24, 'F5': 30, 'G5': 26, 'H5': 34,
        'I5': 'Invented sample. TU22 pp. 44–45, 47 define shifts and points, not the estimated makes.',
        'J5': 'Pending',
    }.items():
        sheet[cell] = value
    format_cells(sheet, f'A5:C{last}', COMPUTED)
    format_cells(sheet, f'D5:J{last}', INPUT)
    format_cells(sheet, f'K5:P{last}', COMPUTED)
    choices(sheet, f'D5:D{last}', ['Estimate','Measured','No independent effect'])
    choices(sheet, f'J5:J{last}', ['Pending','Approved'])
    sheet.freeze_panes = 'D5'
    sheet.auto_filter.ref = f'A4:P{last}'
    # Keep formula references stable; filtering is safe, moving template rows is not.
    sheet['A4'].comment = Comment('Filter by feature ID. Use the template row order and do not sort or move rows.', 'Skyview')


def main():
    book = Workbook()
    make_setup(book)
    make_features(book)
    make_values(book)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    book.save(OUTPUT)


if __name__ == '__main__':
    main()
