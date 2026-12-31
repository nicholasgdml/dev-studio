# Dev Studio 2.4 · Do pedido à revisão

Leia os arquivos em relação a esta pasta. Use dados fictícios e preserve as restrições e permissões do projeto.

1. **Atlas** identifica o público, as tarefas e os critérios de aceite. Compare a proposta com o produto existente. Registre ações, perfis, efeitos e dependências conforme [cobertura](guias/cobertura-24.md). Uma remoção depende de decisão explícita. Uma mudança de lugar precisa de caminho verificável.
2. **Pixel** aplica [design de produto](guias/produto-24.md), mapeia o [fluxo](guias/user-flow.md) e cria um [wireframe](guias/wireframing.md) editável com prévia. Guarde cada revisão em pasta nova. Leia a última cena salva antes de alterar uma cópia. Use o gerador apenas em cenas novas.
3. **Scout** tenta cumprir as tarefas sem roteiro de cliques. Registre primeira ação, dificuldade, risco e resultado conforme a [revisão de UX](guias/ux-review.md). Se o próprio autor revisar, identifique a autorrevisão. Diferencie observação, hipótese e entrevista.
4. **Atlas e Pixel** comparam as evidências no desktop e no celular com o inventário. Corrijam omissões e repitam a revisão. Apresentem decisões e pendências, inclusive as que impedem a entrega. Aguardem a escolha da estrutura antes do [HTML navegável](guias/rapid-prototyping.md).
5. Após aprovação visual e autorização de implementação, prepare a [entrega](guias/design-handoff.md) para Forge. Sentinel verifica [regressões](guias/visual-regression.md). Não inicie implementação com tarefas críticas pendentes.

## Primeiro ensaio

Com Node.js 20+ e o terminal na raiz do projeto, escolha uma pasta inédita e execute em PowerShell.

```powershell
$v = ".dev-studio/visual"
New-Item -ItemType Directory -Path "Design/demo-v01" -ErrorAction Stop
node "$v/desenhar.mjs" "$v/exemplos/catalogo.json" Design/demo-v01/catalogo
node "$v/auditar.mjs" iniciar Design/demo-v01/matriz.json
node "$v/auditar.mjs" procurar Design/demo-v01/catalogo.excalidraw
node "$v/auditar.mjs" verificar Design/demo-v01/catalogo.excalidraw Design/demo-v01/matriz.json
$LASTEXITCODE
```

Abra o SVG para ver a prévia e a cena .excalidraw para editar. O exemplo tem uma largura e a matriz vem sem revisão. Espere código 2. Os arquivos gerados ficam fora da instalação e continuam no disco após a remoção do kit.
