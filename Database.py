import mysql.connector

class Database:
    def __init__(self,banco = "bliblioteca1"):
        self.banco = banco
    
    def connect(self):
        self.conn = mysql.connector.connect(host='localhost', database=self.banco,user='root',password='')
        if self.conn.is_connected():
            self.cursor = self.conn.cursor()
            print("CONECTADO COM SUCESSO")

            bd_info = self.conn.get_server_info()
            print(bd_info)
        else:
            print("ERROR")

    def select(self):
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM aluno;")
            livro = self.cursor.fetchall()
            for item in livro:
                print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]} | {item[4]}")


        except Exception as error:
            print(error)

    def select(self):
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM livro;")
            livro = self.cursor.fetchall()
            for item in livro:
                print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")


        except Exception as error:
            print(error)

    def insert_livro(self,titulo,qtde_pagina,data_publicacao,descricao):
        param = (titulo,qtde_pagina,data_publicacao,descricao)

        self.connect()
        try:
            self.cursor.execute(f'INSERT INTO livro (titulo,qtde_pagina,data_publicacao,descricao) VALUES ("{titulo}","{qtde_pagina}","{data_publicacao}","{descricao}");')
            self.conn.commit()
        except Exception as error:
            print (error)

if __name__ == "__main__":
    banco = Database()
    banco.insert_livro("tutututu max verstappen","200","2026-12-03","tututudu MAX VERTAPPEN")

    