const express = require("express");
const app = express();
app.use(express.json());

let livros = [
  { id: 1, titulo: "Clean Code", autor: "Robert C. Martin", ano: 2008 },
  { id: 2, titulo: "Domain-Driven Design", autor: "Eric Evans", ano: 2003 }
];

app.get("/livros", (req, res) => {
  if (req.headers.accept === "application/xml") {
    let xml = "<livros>";
    for (const l of livros) {
      xml += `<livro><id>${l.id}</id><titulo>${l.titulo}</titulo><autor>${l.autor}</autor><ano>${l.ano}</ano></livro>`;
    }
    xml += "</livros>";
    return res.type("application/xml").send(xml);
  }
  res.json(livros);
});

app.post("/livros", (req, res) => {
  const { id, titulo, autor, ano } = req.body || {};
  if (!id || !titulo || !autor || !ano) {
    return res.status(400).json({ erro: "Envie id, titulo, autor, ano" });
  }
  livros.push({ id, titulo, autor, ano });
  res.status(201).json({ mensagem: "Livro adicionado", livro: { id, titulo, autor, ano } });
});

app.listen(3002, () => console.log("http://localhost:3002"));
