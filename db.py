
import sqlite3

def ligar_bd():
    conn = sqlite3.connect("gestão_tarefas_pessoais.db")
    return conn



"""Aqui eu estou importanto a biblioteca sqlite3 
para ligar a minha base de daos"""