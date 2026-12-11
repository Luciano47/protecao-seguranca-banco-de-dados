# Proteção — Segurança de Banco de Dados 🛡️

Programas de proteção do Luciano, corrigidos e completados:
**consulta parametrizada anti SQL Injection** nas 5 linguagens +
**camada adicional de criptografia** do documento (Fernet).

A regra de ouro: o valor do usuário é **dado**, nunca comando SQL.
Placeholders (`?`, `:doc`, `$1`) mantêm os dois separados.

| Linguagem | Arquivo | Como roda |
|---|---|---|
| Python | `python/seguranca_banco_dados.py` | `python3 python/seguranca_banco_dados.py --teste` |
| PHP | `php/seguranca_banco_dados.php` | `php php/seguranca_banco_dados.php` |
| JavaScript | `javascript/seguranca_banco_dados.js` | `node javascript/seguranca_banco_dados.js` |
| Java | `java/SegurancaBancoDados.java` | `javac` + `java SegurancaBancoDados` |
| C++ | `cpp/seguranca_banco_dados.cpp` | `g++ -std=c++17 -O2` |

Cada programa prova 3 coisas: busca legítima encontra,
`' OR '1'='1` é bloqueado e `DROP TABLE` é bloqueado.
**5 linguagens × 3 verificações = 15/15 aprovadas.**

Demo no navegador: https://luciano47.github.io/protecao-seguranca-banco-de-dados/

Licença MIT.
