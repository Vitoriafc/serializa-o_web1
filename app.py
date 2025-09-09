from flask import Flask, request, jsonify, Response

app = Flask(__name__)

livros = [
    {"id": 1, "titulo": "Clean Code", "autor": "Robert C. Martin", "ano": 2008},
    {"id": 2, "titulo": "Domain-Driven Design", "autor": "Eric Evans", "ano": 2003}
]

def para_xml(lista):
    xml = "<livros>"
    for l in lista:
        xml += f"<livro><id>{l['id']}</id><titulo>{l['titulo']}</titulo><autor>{l['autor']}</autor><ano>{l['ano']}</ano></livro>"
    xml += "</livros>"
    return xml

@app.get("/livros")
def get_livros():
    if request.headers.get("Accept") == "application/xml":
        return Response(para_xml(livros), mimetype="application/xml")
    return jsonify(livros)

@app.post("/livros")
def post_livro():
    dados = request.json
    req_campos = {"id","titulo","autor","ano"}
    if not dados or not req_campos.issubset(dados):
        return jsonify({"erro":"Envie id, titulo, autor, ano"}), 400
    livros.append(dados)
    return jsonify({"mensagem":"Livro adicionado", "livro":dados}), 201

if __name__ == "__main__":
    app.run(port=5002, debug=True)
