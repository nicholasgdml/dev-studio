# Dev Studio 2.4

Monte sua primeira equipe de IA no [Orca](https://orca.dev/) e experimente uma tarefa de verdade. Você vai criar um catálogo que funciona no navegador, testar a busca e pedir uma revisão de usabilidade.

**Comece com uma pasta nova e um único agente.** Os sete perfis já vêm no pacote. Você pode seguir o tutorial sem projeto anterior, Git, bots configurados ou uma versão antiga do Dev Studio.

[Baixar o ZIP](https://github.com/nicholasgdml/dev-studio/archive/refs/heads/main.zip) · [Já tenho um projeto](MANUTENCAO.md) · [Guia do Orca](ORCA.md)

## Instalação

### 1. Prepare o computador

Instale o [Python 3.10 ou superior](https://www.python.org/downloads/). No Windows, abra o PowerShell e digite `python --version`. Se o comando não funcionar, tente `py --version` e use `py` no lugar de `python` nos próximos passos.

O [Orca](https://github.com/stablyai/orca) reúne em um só lugar o projeto, as conversas e os agentes de IA. O Dev Studio fornece instruções para organizar o trabalho desses agentes. Você pode abrir e testar o catálogo antes de conectar uma conta de IA.

### 2. Crie seu primeiro projeto

[Baixe o Dev Studio](https://github.com/nicholasgdml/dev-studio/archive/refs/heads/main.zip), extraia todo o ZIP e abra a pasta que contém `instalar.py` e `modulos`. No Windows, clique na barra de endereço do Explorador de Arquivos, digite `powershell` e pressione Enter.

Copie e execute este comando.

```powershell
python instalar.py "$HOME/MeuPrimeiroStudio" --novo
```

No macOS ou Linux, abra o terminal na pasta extraída e use `python3 instalar.py "$HOME/MeuPrimeiroStudio" --novo`.

O instalador mostra o caminho do projeto. A pasta contém `index.html` e a pasta de instruções `.dev-studio`, que pode ficar oculta. Se o nome já existir, escolha outro. Para simular sem criar arquivos, acrescente `--dry-run` ao comando.

### 3. Teste no navegador

Abra `MeuPrimeiroStudio/index.html` com um clique duplo. A página funciona localmente, sem servidor.

| Experimente | Resultado esperado |
| --- | --- |
| Digite `cafe` e pressione Enter | Aparece apenas Café da serra |
| Busque `arroz` | A página informa que não encontrou resultados |
| Clique em **Limpar filtros** | Os três produtos voltam à lista |

### 4. Abra o Orca e peça uma revisão

[Baixe o Orca para computador](https://orca.dev/), instale e abra a pasta **MeuPrimeiroStudio** como projeto. Escolha um agente disponível, como Codex ou Claude Code, e siga as instruções do provedor para entrar na sua conta. O acesso ao agente depende do provedor e pode ter custos.

Abra uma conversa no projeto e cole o pedido abaixo.

```text
Leia .dev-studio/AGENTS.md, .dev-studio/TEAM.md e .dev-studio/visual/FLUXO.md.
Como Atlas, defina o que a busca de index.html precisa fazer.
Como Scout, avalie o que acontece quando alguém busca arroz e quer voltar à lista.
Como Pixel, proponha uma melhoria para essa situação no celular.
Se estiver sozinho, assuma um papel por vez. Diga o que testou no navegador
e o que apenas inferiu pelo código. Não altere arquivos nesta etapa.
```

Confira se a resposta explica como recuperar a lista e distingue testes de hipóteses. Se o agente não encontrar os perfis, verifique se abriu o projeto criado no passo 2 em vez da pasta do ZIP.

## Como a equipe trabalha

![Atlas delimita o problema, Forge corrige e Sentinel revisa](fluxo.svg)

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

## Continue aprendendo

- [Configurar o Orca e entender os perfis](ORCA.md). A configuração de bots separados é opcional.
- [Criar um wireframe e revisar a cobertura](modulos/FLUXO.md). Para esse exercício, instale [Node.js 20 ou superior](https://nodejs.org/). Execute os comandos na pasta do projeto.
- [Instalar em um projeto existente, atualizar, validar ou remover](MANUTENCAO.md). O instalador mantém o catálogo criado com `--novo` mesmo após a remoção do kit.
