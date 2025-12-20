''' А, Г, В, Б, Г
Вариант A: Сгенерировать синтетические данные для 10 строк (формат: имя,количество,цена).
Вариант Г: Отсортировать таблицу по убыванию значения в колонке "Цена".
Вариант В: Создать документ с заголовком, абзацем текста ("Отчет сгенерирован роботом...") и таблицей.
Вариант Б: Создать PDF "с нуля", вставив в него заголовок и таблицу с данными.
Вариант Г: Упаковать все созданные файлы в ZIP-архив с именем "Отчет_[дата]".
'''
import aspose.words as aw
import pandas as pd
from pathlib import Path
import zipfile
from datetime import datetime
import os

report = Path("report")
report.mkdir(exist_ok=True)

#1
data = [
    ["Q1", 10, 15.50],
    ["Q2", 20, 12.00],
    ["Q3", 15, 25.00],
    ["Q4", 12, 18.00],
    ["Q5", 18, 10.50],
    ["Q6", 25, 22.00],
    ["Q7", 8, 30.00],
    ["Q8", 16, 20.00],
    ["Q9", 14, 19.00],
    ["Q10", 30, 14.00]
]
#2
def SortFun(d):
    return d[2]

data.sort(reverse=True, key=SortFun)
print(data)

df = pd.DataFrame(data, columns=['Имя', 'Кол-во', 'Цена'])
excel_file = report / '11.xlsx'
df.to_excel(excel_file, index=False)
#3
doc = aw.Document()
builder = aw.DocumentBuilder(doc)
builder.writeln("Отчет")
builder.writeln("Отчет сгенерирован роботом.")
builder.insert_paragraph()

table = builder.start_table()
builder.insert_cell()
builder.write("Имя")
builder.insert_cell()
builder.write("Кол-во")
builder.insert_cell()
builder.write("Цена")
builder.end_row()
for row in data:
    builder.insert_cell()
    builder.write(str(row[0]))
    builder.insert_cell()
    builder.write(str(row[1]))
    builder.insert_cell()
    builder.write(str(row[2]))
    builder.end_row()

builder.end_table()
doc.save(str(report / "report_doc.docx"))
#4
doc = aw.Document()
builder = aw.DocumentBuilder(doc)
builder.writeln("Отчет")
builder.insert_paragraph()

table = builder.start_table()
builder.insert_cell()
builder.write("Имя")
builder.insert_cell()
builder.write("Кол-во")
builder.insert_cell()
builder.write("Цена")
builder.end_row()

for row in data:
    builder.insert_cell()
    builder.write(str(row[0]))
    builder.insert_cell()
    builder.write(str(row[1]))
    builder.insert_cell()
    builder.write(str(row[2]))
    builder.end_row()

builder.end_table()
doc.save(str(report / "report_pdf.pdf"))
#5
date_now = datetime.now().strftime('%d-%m-%Y')  
zip_file = f'Отчет_{date_now}.zip'  
zip_file_path = Path(zip_file)
files_to_zip = list(report.glob('*'))

with zipfile.ZipFile(zip_file_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for file_path in files_to_zip:
        zipf.write(file_path, file_path.name)