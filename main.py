from Editora import Editora

nome = input("Digite o nome da editora: ")
cidade = input("Digite a cidade editora: ")
estado = input("Digite o UF da editora: ")

ed1 = Editora(nome,cidade,estado)

ed1.cadastrar()

print(nome,"|",cidade,"|",estado)
