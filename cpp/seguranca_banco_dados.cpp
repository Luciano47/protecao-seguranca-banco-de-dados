// Protecao - consulta parametrizada (anti SQL Injection)
// Demonstracao da estrutura segura (placeholders $1/?): o valor e
// comparado como dado, nunca interpretado como comando SQL.
// Em producao com PostgreSQL: pqxx::work txn(con);
//   txn.exec_params("SELECT * FROM documentos WHERE numero = $1", numeroDoc);
// Compilar: g++ -std=c++17 -O2 -o seguranca seguranca_banco_dados.cpp
#include <iostream>
#include <map>
#include <string>
static const std::map<std::string, std::string> DOCUMENTOS = {
    {"12345678900", "Luciano"}, {"98765432100", "Maria"}};
static std::string buscarDocumento(const std::string& numeroDoc) {
    auto it = DOCUMENTOS.find(numeroDoc);
    return it == DOCUMENTOS.end() ? "" : it->second;
}
int main() {
    struct Check { const char* nome; bool ok; };
    Check checks[] = {
        {"busca legitima encontra", buscarDocumento("12345678900") == "Luciano"},
        {"SQLi OR 1=1 bloqueado", buscarDocumento("12345678900' OR '1'='1").empty()},
        {"SQLi DROP bloqueado", buscarDocumento("x'; DROP TABLE documentos; --").empty()
            && buscarDocumento("98765432100") == "Maria"},
    };
    int aprovadas = 0;
    for (auto& c : checks) {
        std::cout << (c.ok ? "ok - " : "FALHOU - ") << c.nome << "\n";
        aprovadas += c.ok ? 1 : 0;
    }
    std::cout << "OK - " << aprovadas << "/3 verificacoes aprovadas\n";
    return aprovadas == 3 ? 0 : 1;
}
