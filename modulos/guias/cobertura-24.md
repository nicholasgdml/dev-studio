# Auditoria de cobertura funcional

Atlas começa pelas tarefas existentes e solicitadas. Confira telas, rotas, menus, ações por item e em lote, permissões, histórico, recuperação e efeitos externos. Compare com o produto antes de declarar o inventário conferido.

Copie `acoes.json` para a pasta da revisão e substitua o catálogo pelas ações reais. Cada linha tem `id` único em minúsculas sem espaços, `acao`, `termos` alternativos para busca e `obrigatoria` booleana. Use a mesma lista nos três comandos. A lista padrão serve apenas para o exemplo.

```powershell
$s = ".dev-studio/visual/auditar.mjs"
$r = "Design/minha-revisao"
node $s iniciar "$r/matriz.json" "$r/acoes.json"
node $s procurar "$r/telas.excalidraw" "$r/acoes.json"
node $s verificar "$r/telas.excalidraw" "$r/matriz.json" "$r/acoes.json"
```

A pasta já deve existir. `iniciar` cria a matriz sem substituir arquivos. `procurar` sugere IDs a partir de textos curtos, inclusive títulos. `verificar` confere os registros abaixo.

- Preencha `fonte` com caminho e símbolo ou evidência do pedido. Registre `perfil`, `condicao`, `confirmacao`, `falha` e `retorno`. Use `destino` igual a `manter`, `mover`, `unificar` ou `automatizar`.
- Para uma ação opcional, `fora-do-escopo` ou `retirada-aprovada` exige `justificativa` e fonte. Registre a autorização de remoção. Para ações obrigatórias essas exceções geram pendência.
- Em `desktop` e `celular`, descreva `caminho` e informe os IDs de `inicio` e `resultado` da cena consolidada. Use quatro IDs distintos por ação. Confira manualmente se pertencem aos controles, telas e larguras corretas. Refaça a tarefa, documente `revisao` e só então marque `validado` como true.
- Registre `escopo` e `revisor`. Marque `inventarioConferido` como true após comparar a lista com o produto. Revalide após edições. Preserve a matriz da revisão anterior.

O código 0 indica consistência documental, 1 indica erro de entrada e 2 indica pendências. A ferramenta não testa cliques, regras de negócio ou completude do inventário. Uma cena estática não comprova o comportamento da interface.
