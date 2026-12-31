# Primeira sessão no Orca

1. Instale o [Orca](https://github.com/stablyai/orca) e configure o agente que você já utiliza, como Codex ou Claude Code. Confira a conta e as permissões antes de abrir o projeto. Custos e limites dependem do provedor.
2. Execute o [instalador](README.md#instalação) na pasta extraída, apontando para o projeto. Abra esse mesmo diretório no Orca. A pasta do ZIP contém o instalador. A pasta do projeto recebe `.dev-studio`.
3. Abra uma conversa ou use o grupo existente. Em uma conversa antiga peça uma releitura. O kit público fornece instruções locais e funciona sem alterar a configuração global do Orca.

## Confirmar o carregamento

```text
Leia .dev-studio/AGENTS.md, .dev-studio/TEAM.md e .dev-studio/visual/FLUXO.md.
Confirme a versão encontrada e descreva a função de Atlas, Pixel e Scout.
Informe quais perfis estão realmente disponíveis como bots e quais foram
apenas lidos como arquivos. Confira se o gerador e o auditor existem.
Nesta etapa não crie desenhos, não altere arquivos e não implemente nada.
```

Se a resposta mencionar só a edição antiga, confira a raiz aberta, o resultado da simulação e a primeira linha de `.dev-studio/TEAM.md`. Se um bot não puder ler a pasta, confirme seu espaço de trabalho. A leitura manual não comprova descoberta automática.

## Ensaio com um catálogo fictício

Execute o [primeiro ensaio](modulos/FLUXO.md#primeiro-ensaio). Se o plugin Excalidraw estiver disponível, abra uma cópia do arquivo gerado no editor do Orca. Mova um item, salve, feche e reabra. Sem o plugin, use um editor compatível com Excalidraw. O SVG é a prévia do momento da geração e não acompanha edições manuais.

```text
Atlas, leia o fluxo 2.4 e compare as ações Buscar item e Limpar filtros
com o catálogo do ensaio. Peça ao Pixel que identifique o início e o
resultado de cada ação. Peça ao Scout uma revisão sem roteiro.
Se trabalhar sozinho, sinalize a autorrevisão. Liste as evidências que
faltam no celular. Não altere o produto e aguarde minha decisão.
```

O exemplo deve encontrar textos candidatos e apontar pendências. Para iniciar um trabalho real, troque a lista de ações e prepare outra pasta de revisão. [Veja o formato da matriz](modulos/guias/cobertura-24.md).

## Como uso os papéis

- **Atlas** registra o objetivo e o aceite em `TASK.md`. **Arch** entra quando há decisões de arquitetura. **Mentor** pode explicar o raciocínio com um exemplo.
- **Pixel** desenha. **Scout** avalia a experiência e registra obstáculos. Uma revisão independente exige outro revisor.
- **Forge** implementa apenas após autorização. **Sentinel** confere resultados e regressões.

## Memória e ferramentas opcionais

Uso `PROJECT.md` para contexto estável e `HANDOFF.md` para a próxima conversa. Se já houver um Arquivista ou um vault do Obsidian, combine onde registrar decisões e use links para as revisões aprovadas. Arquivista é uma função opcional de documentação, fora dos sete perfis do kit. Evite duplicar notas privadas no Git.

RTK pode reduzir a saída de comandos. Graphify pode ajudar a localizar relações no código. Confirme as conclusões no projeto atual. O instalador não conecta serviços, não importa memórias e não instala esses complementos ou o plugin Excalidraw.
