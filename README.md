# Dev Studio

**Como usar uma equipe de agentes de IA sem chamar a equipe inteira para cada tarefa?** Organizei meu ambiente no Orca para que cada especialista entre quando existe uma decisão concreta para tomar.

![Atlas delimita o problema, Forge corrige e Sentinel revisa](fluxo.svg)

## Como o Orca entra no fluxo

O [Orca](https://github.com/stablyai/orca) é o ambiente em que abro projetos, converso com agentes e acompanho o trabalho. O Dev Studio organiza como esses agentes colaboram. Os sete perfis são arquivos Markdown. Você pode usá-los com um agente só ou distribuir as tarefas entre bots que já configurou.

**Na edição 2.4**, Atlas inventaria o que o produto já faz, Pixel prepara o wireframe e Scout tenta completar as tarefas sem roteiro. O verificador aponta caminhos ainda sem evidência em desktop ou celular. A escolha do desenho, a aprovação visual e a autorização para implementar são decisões separadas.

[Instalar ou atualizar](#instalação) · [Configurar o Orca](ORCA.md) · [Testar o exemplo visual](modulos/FLUXO.md) · [Auditar um projeto](modulos/guias/cobertura-24.md)

## Instalação

**Edição pública 2.4** · Python 3.10+ para instalar · Node.js 20+ para gerar e conferir desenhos. Ambos usam apenas bibliotecas padrão.

[Baixe o ZIP](https://github.com/nicholasgdml/dev-studio/archive/refs/heads/main.zip), extraia a pasta inteira, mantenha `modulos/` ao lado de `instalar.py` e abra o terminal na pasta que contém [instalar.py](instalar.py). Substitua o caminho abaixo por uma pasta de projeto existente. Comece em um projeto de teste.

```powershell
python instalar.py "C:\Projetos\meu-app" --dry-run
python instalar.py "C:\Projetos\meu-app"
```

A instalação cria `.dev-studio` com sete perfis, instruções de equipe e modelos de notas. A pasta `visual/` reúne oito guias, um catálogo de exemplo, o gerador de Excalidraw e SVG e o auditor de cobertura. Abra o projeto no Orca e peça ao agente que leia `.dev-studio/AGENTS.md` e siga o roteiro em **Experimente no Orca**. Sem bots separados, um único agente pode assumir os papéis em sequência. Repita a simulação logo após instalar. O esperado é zero alterações.

### Atualizar da edição pública 2.2

Faça uma cópia de `.dev-studio` e rode os mesmos comandos. O instalador reconhece os arquivos originais de equipe e entrada, atualiza esses dois arquivos e acrescenta o material visual. Preserva notas e perfis locais editados. Se os arquivos de controle ou os módulos distribuídos tiverem mudanças conflitantes, a prévia para antes de gravar. Compare as versões manualmente. Guarde suas revisões em pasta separada.

### Integração opcional com bots existentes

Esta opção altera os perfis **globais** do Orca, afetando outros projetos. Feche o Orca e faça uma cópia da pasta de bots antes de prosseguir. São necessários sete diretórios com os nomes dos agentes em minúsculas ou com sufixo separado por hífen, como `atlas-produto`, cada um com um `SOUL.md`. Em PowerShell, confira a prévia antes de executar a segunda linha.

```powershell
python instalar.py "C:\Projetos\meu-app" --bots "$HOME\.orca\bots" --dry-run
python instalar.py "C:\Projetos\meu-app" --bots "$HOME\.orca\bots"
```

O instalador acrescenta um bloco identificado ao fim de cada perfil. Reabra o Orca para recarregar os arquivos. Use essa opção em uma única instalação por usuário. O programa não cria bots nem configura provedores, chaves, Obsidian, RTK ou Graphify. O modo opcional reconhece blocos intactos da edição pública 2.2. Use somente em instalações que já possuam essa estrutura de arquivos. Ele não é necessário para usar o kit no projeto.

### Remoção

```powershell
python instalar.py "C:\Projetos\meu-app" --remove --dry-run
python instalar.py "C:\Projetos\meu-app" --remove
```

Se ativou a integração global, acrescente `--bots "$HOME\.orca\bots"` a ambos os comandos. Arquivos de projeto modificados são preservados. Se o marcador de instalação ou um bloco global mudar, revise o conflito manualmente. A gravação é feita arquivo por arquivo. Se houver interrupção, confira a prévia antes de repetir.

A remoção não restaura a edição anterior. Para voltar à 2.2, use a cópia feita antes de atualizar. Se restarem notas personalizadas após remover o marcador, guarde-as em outro local antes de reinstalar.

## Como validar

Na pasta extraída, execute `python testar.py -v` com Python 3.10+ e Node.js 20+. Os testes usam diretórios temporários e bots fictícios. Conferem a simulação, a repetição sem mudanças, a proteção de arquivos, a remoção, a geração do desenho e a verificação de evidências. Para experimentar no seu projeto, siga o [ensaio com o catálogo](modulos/FLUXO.md#primeiro-ensaio).

## Um exemplo de trabalho

Imagine que a busca de um catálogo deixa de encontrar “café” quando alguém digita “cafe”. Atlas define o resultado esperado. Forge reproduz a falha, ajusta a comparação e verifica que a grafia original continua na tela. Sentinel testa a busca com e sem acento e confere se uma consulta vazia ainda funciona.

Uma mudança de texto pode ir direto para quem vai editar. Uma alteração que mexe em contratos de API pode precisar de Arch antes da implementação.

| Agente | Quando participa |
| --- | --- |
| Atlas | Decompõe pedidos complexos e define quando a entrega pode ser aceita |
| Scout | Investiga em que ponto de uma jornada o usuário se perde |
| Pixel | Desenha a interação e confere o resultado em telas grandes e pequenas |
| Arch | Avalia limites entre módulos, dados e integrações |
| Forge | Implementa a mudança e executa testes focados |
| Sentinel | Procura regressões, falhas de permissão e casos extremos |
| Mentor | Explica uma decisão técnica com exemplos do projeto |

## Como retomar uma tarefa

![PROJECT guarda contexto, TASK define o objetivo e HANDOFF registra a retomada](detalhe.svg)

Uso arquivos Markdown no projeto para guardar decisões que precisam sobreviver à conversa. O Obsidian ajuda a consultar as notas. RTK e Graphify complementam meu ambiente para reduzir a saída de comandos e explorar relações no código.

## Experimente no Orca

Crie uma conversa em um projeto de teste e cole o roteiro abaixo. Ele funciona como instrução manual, mesmo sem os agentes configurados.

```text
Atue como Atlas. Analise uma busca que diferencia acentos.
Primeiro descreva o comportamento atual e um teste que reproduza a falha.
Defina o aceite: cafe encontra café, a exibição mantém o acento e uma
consulta vazia mantém o comportamento anterior.
Se houver um agente Forge disponível, delegue apenas a correção.
Caso contrário, proponha a alteração local e os testes necessários.
Revise como Sentinel. Separe resultados observados de testes pendentes.
Registre a decisão e o próximo passo sem incluir dados pessoais ou segredos.
```

**Exemplo de nota de retomada**

> **Decisão** — Normalizar só a comparação, preservando o texto original.  
> **Pendente** — Conferir a consulta vazia e a ordenação.  
> **Próximo passo** — Executar os testes de busca e anexar o resultado.

Esta edição pública documenta meu método e oferece um roteiro reutilizável. A instalação pessoal do Orca, os históricos e as memórias locais ficam fora do repositório.
