# Projetos existentes e manutenção

## Instalação

**Edição pública 2.4** · Python 3.10+ para instalar · Node.js 20+ para gerar e conferir desenhos. Ambos usam apenas bibliotecas padrão.

[Baixe o ZIP](https://github.com/nicholasgdml/dev-studio/archive/refs/heads/main.zip), extraia a pasta inteira, mantenha `modulos/` ao lado de `instalar.py` e abra o terminal na pasta que contém [instalar.py](instalar.py). Substitua o caminho abaixo por uma pasta de projeto existente. Comece em um projeto de teste.

```powershell
python instalar.py "C:\Projetos\meu-app" --dry-run
python instalar.py "C:\Projetos\meu-app"
```

A instalação cria `.dev-studio` com sete perfis, instruções de equipe e modelos de notas. A pasta `visual/` reúne oito guias, um catálogo de exemplo, o gerador de Excalidraw e SVG e o auditor de cobertura. Abra o projeto no Orca e peça ao agente que leia `.dev-studio/AGENTS.md` e siga o [roteiro do Orca](ORCA.md). Sem bots separados, um único agente pode assumir os papéis em sequência. Repita a simulação logo após instalar. O esperado é zero alterações.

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

O arquivo `index.html` do modo `--novo` pertence ao projeto e permanece após a remoção. A remoção não restaura a edição anterior. Para voltar à 2.2, use a cópia feita antes de atualizar. Se restarem notas personalizadas após remover o marcador, guarde-as em outro local antes de reinstalar.

## Como validar

Na pasta extraída, execute `python testar.py -v` com Python 3.10+ e Node.js 20+. Os testes usam diretórios temporários e bots fictícios. Conferem a simulação, a repetição sem mudanças, a proteção de arquivos, a remoção, a geração do desenho e a verificação de evidências. Para experimentar no seu projeto, siga o [ensaio com o catálogo](modulos/FLUXO.md#primeiro-ensaio).
