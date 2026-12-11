#!/usr/bin/env python3
"""Protecao - consulta parametrizada (anti SQL Injection) + camada
adicional de criptografia do documento (Fernet, se disponivel).
Baseado nos exemplos do Luciano. Uso: python3 seguranca_banco_dados.py --teste
"""
import sqlite3, sys

def criar_banco():
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE documentos (numero TEXT, nome TEXT)')
    db.executemany('INSERT INTO documentos VALUES (?,?)',
                   [('12345678900', 'Luciano'), ('98765432100', 'Maria')])
    return db

def buscar_documento(db, numero_doc):
    # SEGURO: placeholder ? - o valor nunca vira comando SQL
    return db.execute('SELECT numero, nome FROM documentos WHERE numero = ?',
                      (numero_doc,)).fetchall()

def camada_criptografia():
    try:
        from cryptography.fernet import Fernet
    except ImportError:
        return None
    # A chave deve ficar num cofre de segredos (Vault, Secrets Manager)
    cipher = Fernet(Fernet.generate_key())
    cifrado = cipher.encrypt(b'12345678900')
    return cipher.decrypt(cifrado).decode() == '12345678900' and b'12345678900' not in cifrado

if __name__ == '__main__':
    db = criar_banco()
    checks = [
        ('busca legitima encontra', len(buscar_documento(db, '12345678900')) == 1),
        ('SQLi OR 1=1 bloqueado', buscar_documento(db, "12345678900' OR '1'='1") == []),
        ('SQLi DROP bloqueado', buscar_documento(db, "x'; DROP TABLE documentos; --") == []
         and len(buscar_documento(db, '98765432100')) == 1),
    ]
    cripto = camada_criptografia()
    if cripto is not None:
        checks.append(('camada Fernet cifra e decifra', cripto))
    for nome, ok in checks: print(('ok - ' if ok else 'FALHOU - ') + nome)
    aprovadas = sum(ok for _, ok in checks)
    print(f'OK - {aprovadas}/{len(checks)} verificacoes aprovadas')
    sys.exit(0 if aprovadas == len(checks) else 1)
