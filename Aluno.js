const aluno = { matricula: 2025001, nome: "Carlos Silva", curso: "ADS" };

// 1) Serializar
const jsonData = JSON.stringify(aluno);
console.log("Serializado:", jsonData);

// 2) Desserializar
const obj = JSON.parse(jsonData);
console.log("Curso:", obj.curso);

// 3) Alterar atributo e imprimir
obj.curso = "Sistemas de Informação";
console.log("Alterado:", JSON.stringify(obj));
