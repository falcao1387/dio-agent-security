"""Login seguro: consulta parametrizada + hash de senha (scrypt).

Schema esperado na tabela usuario:

    CREATE TABLE usuario (
        username      TEXT PRIMARY KEY,
        password_hash TEXT NOT NULL
    );

A senha nunca é armazenada em texto puro. O formato gravado em password_hash
é um PHC-like: scrypt$N$r$p$salt_hex$hash_hex.
"""

import contextlib
import hashlib
import hmac
import os
import sqlite3

CAMINHO_BANCO = "banco_de_dados.db"

# Custo do scrypt. Memória ~= 128 * N * r bytes (N=2**14, r=8 -> ~16 MiB).
# Ajuste para ficar em ~100-250 ms por hash no hardware de produção; o
# parâmetro N é guardado no próprio hash, então hashes antigos continuam
# válidos (rehash no próximo login se quiser subir o custo).
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
SCRYPT_MAXMEM = 64 * 1024 * 1024
DKLEN = 32

_HASH_DUMMY = None


def _hash_senha(senha: str, salt: bytes | None = None) -> str:
    """Deriva o hash de uma senha com salt aleatório de 16 bytes."""
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=DKLEN,
        maxmem=SCRYPT_MAXMEM,
    )
    return f"scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}${salt.hex()}${dk.hex()}"


def _verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Compara a senha com o hash usando comparação de tempo constante.

    Os parâmetros do scrypt vêm do banco, então são limitados: sem isso, uma
    linha corrompida (ou inserida por outra falha) poderia pedir uma memória
    ou CPU desproporcional a cada tentativa de login.
    """
    if not isinstance(hash_armazenado, str):
        return False

    partes = hash_armazenado.split("$")
    if len(partes) != 6:
        return False
    algoritmo, n, r, p, salt_hex, hash_hex = partes
    if algoritmo != "scrypt":
        return False

    try:
        n, r, p = int(n), int(r), int(p)
        salt = bytes.fromhex(salt_hex)
    except (ValueError, TypeError):
        return False

    # Só scrypt com parâmetros que este sistema consegue produzir/verificar,
    # com memória limitada a ~32 MiB e p limitado a 4 (custo máximo ~1 s).
    # Se SCRYPT_N/R/P mudarem, atualize estes limites junto.
    if n not in (2**14, 2**15) or not (1 <= r <= 8) or not (1 <= p <= 4):
        return False
    if 128 * n * r > 32 * 1024 * 1024:
        return False
    if len(salt) < 16 or len(hash_hex) != 64:
        return False

    try:
        dk = hashlib.scrypt(
            senha.encode("utf-8"),
            salt=salt,
            n=n,
            r=r,
            p=p,
            dklen=len(hash_hex) // 2,
            maxmem=SCRYPT_MAXMEM,
        )
    except (ValueError, TypeError, MemoryError):
        return False
    return hmac.compare_digest(dk.hex(), hash_hex)


def _hash_dummy() -> str:
    """Hash fixo para o caso de usuário inexistente.

    Evita que a resposta tenha tempo diferente para usuário existente vs.
    inexistente (canal lateral de enumeração de usuários).
    """
    global _HASH_DUMMY
    if _HASH_DUMMY is None:
        # A senha do dummy é irrelevante: só serve para equalizar o tempo.
        _HASH_DUMMY = _hash_senha(os.urandom(32).hex())
    return _HASH_DUMMY


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha or len(usuario) > 150 or len(senha) > 1024:
        return "Acesso Negado."

    # Parâmetros: o valor do usuário NUNCA é interpolado na SQL.
    with contextlib.closing(sqlite3.connect(CAMINHO_BANCO)) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password_hash FROM usuario WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()

    if linha is None:
        _verificar_senha(senha, _hash_dummy())
        return "Acesso Negado."

    # Hash NULL (conta legada sem senha ou migração não concluída): nega e
    # mantém o tempo parecido com o de uma senha errada.
    if linha[0] is None:
        _verificar_senha(senha, _hash_dummy())
        return "Acesso Negado."

    if _verificar_senha(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."


def migrar_senhas_planas(caminho: str = CAMINHO_BANCO) -> int:
    """Converte a coluna antiga 'password' (texto puro) para 'password_hash'.

    Rode uma única vez, com o sistema parado e backup do banco. É idempotente:
    rodar de novo depois que concluído retorna 0 sem alterar nada. Contas com
    senha NULL ficam com password_hash NULL (não conseguem entrar); NULL não
    é segredo, então a coluna 'password' é removida quando não sobra nenhuma
    senha em texto puro.
    """
    with contextlib.closing(sqlite3.connect(caminho)) as conexao:
        cursor = conexao.cursor()
        tabela = cursor.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type = 'table' AND name = 'usuario'"
        ).fetchone()
        if tabela is None:
            raise RuntimeError("tabela 'usuario' não encontrada")

        colunas = {linha[1] for linha in cursor.execute("PRAGMA table_info(usuario)")}
        if "password" not in colunas:
            return 0  # já migrado

        if "password_hash" not in colunas:
            cursor.execute("ALTER TABLE usuario ADD COLUMN password_hash TEXT")

        linhas = cursor.execute(
            "SELECT username, password FROM usuario "
            "WHERE password_hash IS NULL AND password IS NOT NULL"
        ).fetchall()
        for username, senha_plana in linhas:
            cursor.execute(
                "UPDATE usuario SET password_hash = ? WHERE username = ?",
                (_hash_senha(senha_plana), username),
            )

        restantes = cursor.execute(
            "SELECT COUNT(*) FROM usuario "
            "WHERE password IS NOT NULL AND password_hash IS NULL"
        ).fetchone()[0]
        if restantes == 0:
            cursor.execute("ALTER TABLE usuario DROP COLUMN password")

        conexao.commit()
        return len(linhas)