# App de organização de finanças pessoais (vibe coding)

App de uma página só (`index.html`, sem build, sem servidor, sem conta): cadastra entradas e saídas, mostra saldo e gastos por categoria. Os dados ficam no `localStorage` do navegador; nada sai da máquina.

## Como rodar
Abra `index.html` no navegador, ou publique a pasta no GitHub Pages.

## Como foi feito (vibe coding)
Prompt usado com um agente de IA:
> Crie um app web de finanças pessoais em um único arquivo HTML. Campos: descrição, valor, tipo (entrada/saída) e categoria. Mostre total de entradas, saídas e saldo (verde se positivo, vermelho se negativo), uma lista de lançamentos com botão de remover e barras de gasto por categoria. Salve no localStorage. Sem bibliotecas, mobile first, tema escuro.

Revisão feita à mão depois da geração: valores sempre positivos (`Math.abs`), texto inserido com `textContent` (evita injeção de HTML), formatação em reais pelo `toLocaleString`.

## Próximos passos
Exportar CSV, metas por categoria, filtro por mês.
