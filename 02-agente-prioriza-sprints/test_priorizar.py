from priorizar import classificar, priorizar


def test_seguranca_e_bug_vem_antes_de_feature():
    itens = [
        {"titulo": "Adicionar tema escuro", "descricao": "adicionar opcao", "valor": 2, "urgencia": 1, "esforco": 3},
        {"titulo": "Token no log", "descricao": "vazamento de token", "valor": 5, "urgencia": 4, "esforco": 2},
        {"titulo": "Erro no checkout", "descricao": "crash", "valor": 5, "urgencia": 5, "esforco": 3},
    ]
    r = priorizar(itens)
    assert r[-1]["titulo"] == "Adicionar tema escuro"
    assert {r[0]["categoria"], r[1]["categoria"]} == {"seguranca", "bug"}


def test_capacidade_marca_o_que_nao_cabe():
    itens = [
        {"titulo": "Erro A", "descricao": "bug", "valor": 5, "urgencia": 5, "esforco": 8},
        {"titulo": "Erro B", "descricao": "bug", "valor": 4, "urgencia": 4, "esforco": 8},
    ]
    r = priorizar(itens, capacidade=10)
    assert r[0]["cabe_na_sprint"] is True
    assert r[1]["cabe_na_sprint"] is False


def test_sem_palavra_chave_vira_feature():
    assert classificar({"titulo": "Algo", "descricao": ""}) == "feature"
