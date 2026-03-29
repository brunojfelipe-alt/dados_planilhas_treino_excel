import pandas as pd
from pathlib import Path
import sys
import openpyxl
x = 0
def reset(texto):

    if isinstance(texto, str):
        return texto.strip().upper().replace(" ", "-").replace("/", "-")
    else:
        return texto




        
        

dados = Path(sys.argv[1])
planilha = list(dados.glob("*.xlsx"))
df1 = pd.read_excel(planilha[0], sheet_name="sales_january")
df2 = pd.read_excel(planilha[0], sheet_name="sales_february")
df1 = df1.dropna(subset=["Quantidade", "Preço Unitário"])
df2 = df2.dropna(subset=["Quantidade", "Preço Unitário"])

df1 = df1[
    (df1["Quantidade"] > 0) &
    (df1["Preço Unitário"] > 0)
]
df2 = df2[
    (df2["Quantidade"] > 0) &
    (df2["Preço Unitário"] > 0)
]
for c in range(0, 7):
    df1.iloc[:, c] = df1.iloc[:, c].apply(reset)
    df2.iloc[:, c] = df2.iloc[:, c].apply(reset)
print(df1)

# python script.py relatorios_mensais