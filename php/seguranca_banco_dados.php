<?php
declare(strict_types=1);
// Protecao - PDO com consulta parametrizada (anti SQL Injection)
// Demo com SQLite em memoria; em producao troque o DSN pelo MySQL.
// Uso: php seguranca_banco_dados.php
$pdo = new PDO('sqlite::memory:', null, null, [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
]);
$pdo->exec('CREATE TABLE documentos (numero TEXT, nome TEXT)');
$ins = $pdo->prepare('INSERT INTO documentos VALUES (:numero, :nome)');
foreach ([['12345678900','Luciano'], ['98765432100','Maria']] as [$n, $nome]) {
    $ins->execute([':numero' => $n, ':nome' => $nome]);
}
function buscarDocumento(PDO $pdo, string $numeroDoc): array {
    // SEGURO: prepara a estrutura e vincula o valor depois
    $stmt = $pdo->prepare('SELECT numero, nome FROM documentos WHERE numero = :doc');
    $stmt->bindParam(':doc', $numeroDoc, PDO::PARAM_STR);
    $stmt->execute();
    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}
$checks = [
    'busca legitima encontra' => count(buscarDocumento($pdo, '12345678900')) === 1,
    'SQLi OR 1=1 bloqueado' => buscarDocumento($pdo, "12345678900' OR '1'='1") === [],
    'SQLi DROP bloqueado' => buscarDocumento($pdo, "x'; DROP TABLE documentos; --") === []
        && count(buscarDocumento($pdo, '98765432100')) === 1,
];
$aprovadas = 0;
foreach ($checks as $nome => $ok) { echo ($ok ? 'ok - ' : 'FALHOU - ') . $nome . PHP_EOL; $aprovadas += $ok ? 1 : 0; }
echo "OK - $aprovadas/" . count($checks) . " verificacoes aprovadas" . PHP_EOL;
exit($aprovadas === count($checks) ? 0 : 1);
