import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference

d = pd.read_csv("data/clean_orders.csv")
wb = Workbook(); s = wb.active; s.title = "Summary"; data = wb.create_sheet("Data")
data.append(list(d.columns))
for row in d.itertuples(index=False):
    data.append(list(row))
data.freeze_panes = "A2"; data.auto_filter.ref = data.dimensions
n = len(d) + 1
col = {c: chr(65 + i) for i, c in enumerate(d.columns)}
rng = lambda c: f"Data!${col[c]}$2:${col[c]}${n}"

s.append(["E-commerce Sales Summary (synthetic data)"]); s.append([])
s.append(["Total revenue", f"=SUM({rng('revenue')})"])
s.append(["Total orders", f"=COUNTA({rng('order_id')})"])
s.append(["Delivered orders", f'=COUNTIF({rng("status")},"Delivered")'])
s.append(["Average delivered order value", "=IFERROR(B3/B5,0)"])
s.append(["Return rate", f'=IFERROR(COUNTIF({rng("status")},"Returned")/B4,0)'])
s.append([]); s.append(["Category", "Revenue", "Orders"])
for c in sorted(d.category.unique()):
    r = s.max_row + 1
    s.append([c, f"=SUMIFS({rng('revenue')},{rng('category')},A{r})", f"=COUNTIF({rng('category')},A{r})"])
end = s.max_row
for row in s.iter_rows():
    for c in row: c.font = Font(name="Arial")
for r in (3, 6): s.cell(r, 2).number_format = "#,##0"
s["B7"].number_format = "0.0%"
for r in range(10, end + 1): s.cell(r, 2).number_format = "#,##0"
s["A1"].font = Font(name="Arial", bold=True, size=14)
for c in s[9]:
    c.font = Font(name="Arial", bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F4E78")
s.column_dimensions["A"].width = 32; s.column_dimensions["B"].width = 16
for c in col.values(): data.column_dimensions[c].width = 14

ch = BarChart(); ch.title = "Revenue by category"; ch.roundedCorners = False
ch.add_data(Reference(s, min_col=2, min_row=9, max_row=end), titles_from_data=True)
ch.set_categories(Reference(s, min_col=1, min_row=10, max_row=end))
ch.legend = None; ch.title.overlay = False; ch.x_axis.delete = False; ch.y_axis.delete = False
s.add_chart(ch, "E3")
wb.save("excel/sales_report.xlsx")
