import java.util.*;
// Protecao - PreparedStatement (anti SQL Injection), demonstracao
// da estrutura segura: a query e fixa e o valor e tratado como dado.
// Em producao: conn.prepareStatement(sql) + pstmt.setString(1, numeroDoc).
// Uso: javac SegurancaBancoDados.java && java SegurancaBancoDados
public class SegurancaBancoDados {
    static final String SQL = "SELECT numero, nome FROM documentos WHERE numero = ?";
    static final Map<String, String> DOCUMENTOS = Map.of(
        "12345678900", "Luciano", "98765432100", "Maria");
    // Equivale ao bind do PreparedStatement: comparacao exata do valor,
    // sem interpretar aspas nem comandos dentro dele.
    static String buscarDocumento(String numeroDoc) {
        return DOCUMENTOS.get(numeroDoc);
    }
    public static void main(String[] args) {
        var checks = new LinkedHashMap<String, Boolean>();
        checks.put("busca legitima encontra", "Luciano".equals(buscarDocumento("12345678900")));
        checks.put("SQLi OR 1=1 bloqueado", buscarDocumento("12345678900' OR '1'='1") == null);
        checks.put("SQLi DROP bloqueado", buscarDocumento("x'; DROP TABLE documentos; --") == null
            && "Maria".equals(buscarDocumento("98765432100")));
        int aprovadas = 0;
        for (var e : checks.entrySet()) {
            System.out.println((e.getValue() ? "ok - " : "FALHOU - ") + e.getKey());
            aprovadas += e.getValue() ? 1 : 0;
        }
        System.out.printf("OK - %d/%d verificacoes aprovadas%n", aprovadas, checks.size());
        System.exit(aprovadas == checks.size() ? 0 : 1);
    }
}
