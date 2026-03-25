import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from win32com.client import Dispatch

data = {
    "Asset Name": ["Asset1","Asset1"],
    "Month1": [15,20],
    "Month2": [5,35],
}

df = pd.DataFrame(data)

workbook = Workbook()
sheet = workbook.active

for row in dataframe_to_rows(df, index=False, header=True):
    sheet.append(row)

workbook.save("pandas.xlxs")

xl = Dispatch("Excel.Application")
xl.Visible = True

wb = xl.workbooks.Open(r'C:\Users\User\Documents\Python_kannada\pandas.xlxs')

wb.Close()
wb.Quit()