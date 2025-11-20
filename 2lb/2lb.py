import aspose.words as aw
import pandas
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

data.to_excel('11.xlsx')