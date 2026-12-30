from xlrd import *

wb = open_workbook("test_data/login_data.xlsx")
sheet = wb.sheet_by_name("Sheet1")

def read_second_row():
    row = sheet.row_values(1)
    un = row[1]
    pwd = row[2]
    return un,pwd