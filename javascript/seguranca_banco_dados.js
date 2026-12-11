// Protecao - consulta parametrizada (anti SQL Injection)
// Demo com SQLite embutido do Node; em producao use mysql2 com pool.execute.
// Uso: node seguranca_banco_dados.js
const { DatabaseSync } = require('node:sqlite');
const db = new DatabaseSync(':memory:');
db.exec('CREATE TABLE documentos (numero TEXT, nome TEXT)');
const ins = db.prepare('INSERT INTO documentos VALUES (?, ?)');
ins.run('12345678900', 'Luciano');
ins.run('98765432100', 'Maria');
function buscarDocumento(numeroDoc) {
  // SEGURO: placeholder ? mantem dado separado do comando SQL
  return db.prepare('SELECT numero, nome FROM documentos WHERE numero = ? LIMIT 1')
           .get(numeroDoc) || null;
}
const checks = [
  ['busca legitima encontra', buscarDocumento('12345678900')?.nome === 'Luciano'],
  ['SQLi OR 1=1 bloqueado', buscarDocumento("12345678900' OR '1'='1") === null],
  ['SQLi DROP bloqueado', buscarDocumento("x'; DROP TABLE documentos; --") === null
    && buscarDocumento('98765432100')?.nome === 'Maria'],
];
let aprovadas = 0;
for (const [nome, ok] of checks) { console.log((ok ? 'ok - ' : 'FALHOU - ') + nome); aprovadas += ok ? 1 : 0; }
console.log(`OK - ${aprovadas}/${checks.length} verificacoes aprovadas`);
process.exit(aprovadas === checks.length ? 0 : 1);
