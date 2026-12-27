# Dev Studio

**Como usar uma equipe de agentes de IA sem chamar a equipe inteira para cada tarefa?** Organizei meu ambiente no Orca para que cada especialista entre quando existe uma decisão concreta para tomar.

![Atlas delimita o problema, Forge corrige e Sentinel revisa](fluxo.svg)

## Instalação

**Edição pública baseada no Dev Studio 2.2** · Python 3.10 ou superior · sem dependências externas.

[Baixe o ZIP](https://github.com/nicholasgdml/dev-studio/archive/refs/heads/main.zip), extraia e abra o terminal na pasta que contém [instalar.py](instalar.py). Substitua o caminho abaixo por uma pasta de projeto existente. Comece em um projeto de teste.

```powershell
python instalar.py "C:\Projetos\meu-app" --dry-run
python instalar.py "C:\Projetos\meu-app"
```

A instalação cria `.dev-studio` com sete perfis, instruções de equipe e modelos de notas. Abra o projeto no Orca e peça ao agente que leia `.dev-studio/AGENTS.md` e siga o roteiro em **Experimente no Orca**. Sem bots separados, um único agente pode assumir os papéis em sequência. Repita a simulação logo após instalar. O esperado é zero alterações.

### Integração opcional com bots existentes

Esta opção altera os perfis **globais** do Orca, afetando outros projetos. Feche o Orca e faça uma cópia da pasta de bots antes de prosseguir. São necessários sete diretórios com os nomes dos agentes em minúsculas ou com sufixo separado por hífen, como `atlas-produto`, cada um com um `SOUL.md`. Em PowerShell, confira a prévia antes de executar a segunda linha.

```powershell
python instalar.py "C:\Projetos\meu-app" --bots "$HOME\.orca\bots" --dry-run
python instalar.py "C:\Projetos\meu-app" --bots "$HOME\.orca\bots"
```

O instalador acrescenta um bloco identificado ao fim de cada perfil. Reabra o Orca para recarregar os arquivos. Use essa opção em uma única instalação por usuário. O programa não cria bots nem configura provedores, chaves, Obsidian, RTK ou Graphify. A edição pública é independente do atualizador pessoal 2.2 e recusa pastas de projeto de outras versões.

### Remoção

```powershell
python instalar.py "C:\Projetos\meu-app" --remove --dry-run
python instalar.py "C:\Projetos\meu-app" --remove
```

Se ativou a integração global, acrescente `--bots "$HOME\.orca\bots"` a ambos os comandos. Arquivos de projeto modificados são preservados. Se o marcador de instalação ou um bloco global mudar, revise o conflito manualmente. A gravação é feita arquivo por arquivo. Se houver interrupção, confira a prévia antes de repetir.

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

---

[Nicholas Leal](https://github.com/nicholasgdml) · [Orbia](https://github.com/nicholasgdml/orbia) · [Speak Yourself](https://github.com/nicholasgdml/speak-yourself)

