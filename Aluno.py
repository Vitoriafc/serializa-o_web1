import json

aluno = {"matricula": 2025001, "nome": "Carlos Silva", "curso": "ADS"}

# 1) Serializar
json_data = json.dumps(aluno)
print("Serializado:", json_data)

# 2) Desserializar
obj = json.loads(json_data)
print("Curso:", obj["curso"])

# 3) Alterar atributo e imprimir
obj["curso"] = "Sistemas de Informação"
print("Alterado:", json.dumps(obj))
