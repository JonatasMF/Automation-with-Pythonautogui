# Importando as bibliotecas necessárias
import pyautogui as pg
import time as tm
import pandas as pd

link_sistem = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Abrindo o navegador e acessando o sistema
pg.PAUSE = 0.5
pg.press("win")
pg.write("chrome")
pg.press("enter")
tm.sleep(4)
pg.hotkey("ctrl","l")
pg.press("backspace")
pg.write(link_sistem)
pg.press("enter")
tm.sleep(4)

# Fazendo login no sistema.
pg.press("tab")
pg.write("pythonimpressionador@gmail.com")
pg.press("tab")
pg.write("1234")
tm.sleep(2)
pg.press("tab")
pg.press("enter")

# Leitura da tabela de produtos
tab1 = pd.read_csv("produtos.csv")
print(tab1)

# Função para cadastro dos produtos no sistema, utilizando as coordenadas encontradas no arquivo auxiliar.py
for linha in tab1.index:
    codigo = tab1.loc[linha,"codigo"]
    marca = tab1.loc[linha,"marca"]
    tipo = tab1.loc[linha,"tipo"]
    categoria1 = str(tab1.loc[linha,"categoria"])
    preco = str(tab1.loc[linha,"preco_unitario"])
    custo = str(tab1.loc[linha,"custo"])
    obs = str(tab1.loc[linha,"obs"])
    pg.click(513,255)
    pg.write(codigo)
    pg.press("tab")
    pg.write(marca)
    pg.press("tab")
    pg.write(tipo)
    pg.press("tab")
    pg.write(categoria1)
    pg.press("tab")
    pg.write(preco)
    pg.press("tab")
    pg.write(custo)
    pg.press("tab")
    pg.write(obs)
    pg.press("tab")
    pg.press("enter")
    pg.scroll(5000)
    




                                 

                                 

                                 
                                 