from openpyxl import Workbook
from win32com.client import Dispatch

workbook = Workbook()
sheet = workbook.active

sheet["A1"] = "hello"
sheet["B1"] = "bhumika"

workbook.save(filename="pyautomate.xlxs")

cell = sheet["A1"]
cell.value = "Greetings"
print(cell.value)

workbook.save(filename="pyautomate.xlxs")

xl = Dispatch("Excel.Application")
xl.Visible = True

wb = xl.Workbooks.Open(r'C:\Users\User\Documents\Python_kannada\pyautomate.xlxs')