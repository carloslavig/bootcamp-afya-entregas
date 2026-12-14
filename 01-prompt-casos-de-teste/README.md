# Prompt: gerar casos de teste de uma feature

## Como usar
Copie o bloco "Prompt final", troque o que está entre colchetes pela sua feature e cole em qualquer IA (ChatGPT, Claude, Gemini).

## Prompt final

```text
Você é um analista de QA sênior. Gere casos de teste para a funcionalidade descrita abaixo.

Funcionalidade: [nome da feature, em uma linha]
Produto: [sistema ao qual ela pertence]
Quem usa: [perfil do usuário]

Como funciona (caminho principal, do primeiro clique até a confirmação na tela):
1. [passo 1]
2. [passo 2]
3. [passo 3]

Regras de negócio que valem para essa funcionalidade:
- [regra 1, ex.: limite de caracteres do campo X]
- [regra 2, ex.: antecedência mínima]
- [regra 3, ex.: perfil que pode ou não executar a ação]

Cubra obrigatoriamente estes tipos de caso:
- Caminho feliz: a execução completa, sem erro.
- Caminho alternativo: [variação válida que também precisa funcionar].
- Erro e validação: uma tentativa que viola cada regra listada acima.
- Borda: valor no limite exato e valor logo fora do limite.

Quantidade: [10] casos no total, com pelo menos 1 de cada tipo.

Formato da resposta: tabela em Markdown com as colunas ID, Título, Tipo, Pré-condição, Passos, Resultado esperado.

O que evitar:
- Não invente campo, botão, tela ou mensagem que não aparece na descrição acima.
- Não repita o mesmo caso com outro título.
- Não escreva resultado esperado vago como "o sistema funciona corretamente". Diga o que aparece na tela.
- Se faltar informação para algum caso, liste a dúvida no final em vez de supor.
```

## Exemplo preenchido (fictício)

```text
Você é um analista de QA sênior. Gere casos de teste para a funcionalidade descrita abaixo.

Funcionalidade: solicitar reserva de quarto em um anúncio de hospedagem
Produto: site de reservas de uma pousada
Quem usa: hóspede logado

Como funciona:
1. O hóspede escolhe o quarto e as datas de entrada e saída.
2. Informa o número de hóspedes.
3. Clica em "Solicitar reserva" e vê a mensagem "Pedido enviado, aguarde a confirmação".

Regras de negócio que valem para essa funcionalidade:
- A estadia mínima é de 2 noites.
- O quarto comporta no máximo 4 hóspedes.
- A data de entrada não pode ser anterior a hoje.

Cubra obrigatoriamente estes tipos de caso:
- Caminho feliz: pedido completo com 2 noites e 2 hóspedes.
- Caminho alternativo: hóspede altera as datas antes de enviar.
- Erro e validação: 1 noite; 5 hóspedes; data de entrada no passado.
- Borda: exatamente 2 noites; exatamente 4 hóspedes; entrada hoje.

Quantidade: 10 casos no total, com pelo menos 1 de cada tipo.

Formato da resposta: tabela em Markdown com as colunas ID, Título, Tipo, Pré-condição, Passos, Resultado esperado.

O que evitar:
- Não invente campo, botão, tela ou mensagem que não aparece na descrição acima.
- Não repita o mesmo caso com outro título.
- Não escreva resultado esperado vago. Diga o que aparece na tela.
- Se faltar informação para algum caso, liste a dúvida no final em vez de supor.
```

## Por que funciona
- **Contexto e papel** (QA sênior, quem usa) reduzem respostas genéricas.
- **Regras de negócio explícitas** impedem a IA de inventar validações que o sistema não tem.
- **Tipos de caso nomeados** forçam casos de erro e de borda, não só variações do caminho feliz.
- **Formato fixo** (tabela) deixa a saída pronta para colar numa planilha ou ferramenta de teste.
- **Lista do que evitar** corta invenção e resultado vago.
