# Dev Studio

**Como usar uma equipe de agentes de IA sem chamar a equipe inteira para cada tarefa?** Organizei meu ambiente no Orca para que cada especialista entre quando existe uma decisão concreta para tomar.

![Atlas delimita o problema, Forge corrige e Sentinel revisa](fluxo.svg)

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
