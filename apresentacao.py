#!/usr/bin/env python3
"""Cartão de apresentação de Luciano Alves Bucci no terminal.

Uso:
    python3 apresentacao.py           # mostra o cartão (demo)
    python3 apresentacao.py --teste   # roda os testes internos
"""

import sys

NOME = "Luciano Alves Bucci"
GITHUB = "https://github.com/Luciano47"
TEMAS = [
    "Segurança de dados",
    "Ciência de dados",
    "Python",
    "PHP",
    "C++",
]
PROJETOS = [
    ("analisador-logs-seguranca", "trilha de segurança + ciência de dados em 6 passos"),
    ("seguran-a-PHP", "analisador de segurança de código PHP com demo online"),
    ("financas-pessoais", "controle de finanças pessoais em Python com SQLite"),
    ("monitor-integridade-arquivos-cpp", "monitor de integridade de arquivos em C++"),
]


def montar_cartao(nome=NOME, github=GITHUB, temas=TEMAS, projetos=PROJETOS):
    """Monta o cartão de apresentação como texto (moldura ajustada ao conteúdo)."""
    linhas = [
        f"👋 Olá, eu sou {nome}",
        f"🐙 GitHub: {github}",
        "",
        "🔐 Temas que estudo e pratico:",
    ]
    linhas += [f"   • {tema}" for tema in temas]
    linhas += ["", "🚀 Projetos em destaque:"]
    linhas += [f"   • {repo} — {desc}" for repo, desc in projetos]
    linhas += ["", "Programas corrigidos, testados e documentados, um por um."]

    largura = max(len(linha) for linha in linhas)
    borda = "+" + "-" * (largura + 2) + "+"
    corpo = [f"| {linha:<{largura}} |" for linha in linhas]
    return "\n".join([borda, *corpo, borda])


def testar():
    cartao = montar_cartao()
    assert NOME in cartao, "nome deve aparecer no cartão"
    assert GITHUB in cartao, "link do GitHub deve aparecer"
    for tema in TEMAS:
        assert tema in cartao, f"tema ausente: {tema}"
    for repo, _ in PROJETOS:
        assert repo in cartao, f"projeto ausente: {repo}"
    linhas = cartao.splitlines()
    assert len({len(linha) for linha in linhas}) == 1, "moldura deve ter largura uniforme"
    assert linhas[0].startswith("+") and linhas[-1].startswith("+")
    # Cartão personalizado também funciona
    outro = montar_cartao("Teste", "https://exemplo", ["X"], [("repo", "desc")])
    assert "Teste" in outro and "repo" in outro
    print("OK - apresentacao.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        print(montar_cartao())
