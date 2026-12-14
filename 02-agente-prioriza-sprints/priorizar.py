"""Agente que classifica e prioriza itens de sprint.

Roda sem internet e sem chave: classifica por regras (palavras-chave) e ordena por
pontuacao = (valor * urgencia) / esforco. Se existir a variavel de ambiente ANTHROPIC_API_KEY,
um LLM pode refinar a classificacao (ver `refinar_com_llm`), mas o fluxo base nao depende dele.

Uso:  python priorizar.py itens.json
"""
import json
import os
import sys

# categoria -> palavras-chave (minusculas). shortcut: regras simples, trocar por LLM se crescer.
CATEGORIAS = {
    "bug": ["erro", "falha", "bug", "quebra", "nao funciona", "crash", "travando"],
    "seguranca": ["senha", "vazamento", "seguranca", "permissao", "token"],
    "divida_tecnica": ["refator", "migrar", "legado", "teste", "performance", "lento"],
    "feature": ["nova", "criar", "adicionar", "tela", "relatorio", "integracao"],
}
PESO_CATEGORIA = {"seguranca": 3, "bug": 2, "feature": 1.5, "divida_tecnica": 1}


def classificar(item: dict) -> str:
    texto = f"{item.get('titulo', '')} {item.get('descricao', '')}".lower()
    for cat, palavras in CATEGORIAS.items():
        if any(p in texto for p in palavras):
            return cat
    return "feature"


def pontuar(item: dict) -> float:
    valor = item.get("valor", 3)        # 1 a 5
    urgencia = item.get("urgencia", 3)  # 1 a 5
    esforco = max(item.get("esforco", 3), 1)  # pontos de historia, minimo 1
    base = (valor * urgencia) / esforco
    return round(base * PESO_CATEGORIA[item["categoria"]], 2)


def priorizar(itens: list, capacidade: int = 0) -> list:
    for it in itens:
        it["categoria"] = classificar(it)
        it["pontuacao"] = pontuar(it)
    ordenados = sorted(itens, key=lambda i: i["pontuacao"], reverse=True)
    if capacidade:  # corta o que nao cabe na sprint
        usado = 0
        for it in ordenados:
            usado += it.get("esforco", 3)
            it["cabe_na_sprint"] = usado <= capacidade
    return ordenados


def refinar_com_llm(itens: list) -> list:  # pragma: no cover - opcional
    """Ponto de extensao: enviar so titulos (sem dados pessoais) a um LLM para revisar a categoria."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return itens
    return itens


if __name__ == "__main__":
    caminho = sys.argv[1] if len(sys.argv) > 1 else "itens_exemplo.json"
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    resultado = priorizar(refinar_com_llm(dados["itens"]), dados.get("capacidade", 0))
    for pos, it in enumerate(resultado, 1):
        marca = "" if it.get("cabe_na_sprint", True) else "  (fora da sprint)"
        print(f"{pos}. [{it['categoria']}] {it['titulo']} - pontuacao {it['pontuacao']}{marca}")
