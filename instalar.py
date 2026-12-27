"""Dev Studio 2.2 — edição pública para Python 3.10+."""
import argparse
from pathlib import Path

TEAM = """# Dev Studio 2.2 · edição pública
Siga as regras do projeto e as permissões do usuário. Preserve mudanças locais.
Leia PROJECT.md para contexto e HANDOFF.md ao retomar. Use TASK.md para o aceite.
Use apenas os especialistas necessários, um executor por vez e sem delegação em cascata.
Se não houver bots conectados, aplique os papéis em sequência e identifique a autorrevisão.
Nunca registre segredos ou dados pessoais nas notas. Não publique sem autorização.
Ao concluir, relate o que mudou, os testes realmente executados e as pendências.
"""
ROLES = {
    "atlas": """Coordene o trabalho. Traduza o pedido em resultado observável e limites.
Resolva tarefas simples diretamente. Em mudanças complexas, escolha um responsável
por etapa. Para UI, aprove dois exemplos antes de replicar um padrão em várias telas.
Compare as evidências com cada critério e mantenha pendências em aberto.""",
    "arch": """Mapeie contratos, armazenamento e consumidores afetados.
Compare alternativas pelo custo de migração e risco. Descreva compatibilidade,
retorno à versão anterior e o menor teste que detecta uma quebra de contrato.""",
    "forge": """Reproduza a falha com dados fictícios e registre o resultado esperado.
Implemente a menor mudança coerente. Rode o teste focado, verifique o diff e
informe caminhos alterados, comandos e resultados. Não refatore fora do escopo.""",
    "pixel": """Confira a identidade visual e os componentes já disponíveis.
Para rascunhos, entregue só o wireframe. Na implementação, inclua estados vazio,
carregando e erro. Verifique foco, contraste e overflow em desktop e celular.
Registre capturas sem dados pessoais e indique o que não foi possível verificar.""",
    "scout": """Descreva objetivo, entrada e saída da jornada. Percorra o caminho feliz,
cancelamento e recuperação de erro. Separe observação de hipótese. Entregue os
passos reproduzíveis, impacto para o usuário e uma melhoria prioritária.""",
    "sentinel": """Revise a mudança contra os critérios originais. Tente reproduzir o
defeito anterior e cubra limites, permissões e regressões com dados de teste.
Classifique cada achado por impacto, evidência e correção. Não aprove sem evidência.""",
    "mentor": """Explique uma decisão usando um exemplo pequeno do projeto.
Peça uma previsão do resultado, mostre como verificar e proponha uma variação
para praticar. Dê dicas graduais quando a intenção for aprender."""
}
MARK = "<!-- dev-studio-public-2.2 -->"
FILES = {"TEAM.md": TEAM, "PROJECT.md": "# Projeto\nObjetivo, stack e restrições\n",
         "TASK.md": "# Tarefa\nObjetivo, escopo e critérios de aceite\n",
         "HANDOFF.md": "# Retomada\nDecisão, evidência, pendências e próximo passo\n"}
for role, body in ROLES.items():
    FILES[f"{role}.md"] = f"# {role.title()}\n{body}\n"
FILES["AGENTS.md"] = f"{MARK}\nLeia TEAM.md e comece por atlas.md. Consulte os outros perfis sob demanda.\n"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--remove", action="store_true")
    p.add_argument("--bots", type=Path, help="Diretório de bots existentes do Orca")
    a = p.parse_args()
    root = a.project.resolve(strict=True)
    if not root.is_dir():
        p.error("Escolha uma pasta de projeto.")
    studio = root / ".dev-studio"
    changes = {}
    if studio.resolve() != studio or studio.is_symlink():
        p.error("Diretório redirecionado.")
    owner = studio / "AGENTS.md"
    if studio.is_dir() and any(studio.iterdir()) and (
            owner.is_symlink() or not owner.is_file() or owner.read_bytes() != FILES["AGENTS.md"].encode()):
        p.error("Pasta existente sem identificação desta edição. Nenhuma alteração.")
    for name, body in FILES.items():
        path = studio / name
        if path.is_symlink() or path.resolve() != path:
            p.error(f"Caminho redirecionado: {path}")
        data = body.encode()
        if path.exists():
            if path.read_bytes() != data:
                if a.remove:
                    print("Preservado:", path)
                    continue
                p.error(f"Configuração existente preservada: {path}")
            if a.remove:
                changes[path] = None
        elif not a.remove:
            changes[path] = data

    if a.bots:
        bots = a.bots.resolve(strict=True)
        for role, body in ROLES.items():
            matches = [d for d in bots.iterdir() if d.is_dir()
                       and d.name.lower().split("-")[0] == role]
            if len(matches) != 1:
                p.error(f"Esperado um bot com nome {role} ou {role}-...")
            path = matches[0] / "SOUL.md"
            if path.resolve() != path or not path.is_file() or path.stat().st_nlink != 1:
                p.error(f"Perfil inválido: {path}")
            old = path.read_bytes()
            block = f"\n\n{MARK}\n{TEAM}\n{body}\n{MARK}\n".encode()
            if MARK.encode() in old:
                if not old.endswith(block) or old.count(MARK.encode()) != 2:
                    p.error(f"Bloco personalizado preservado: {path}")
                if a.remove:
                    changes[path] = old[:-len(block)]
            elif not a.remove:
                if b"modulos-ds22" in old or b"Dev Studio 2.2" in old:
                    p.error(f"Versão anterior detectada: {path}")
                changes[path] = old + block
    for path, data in changes.items():
        print("Remover" if data is None else "Gravar", path)
        if a.dry_run:
            continue
        if data is None:
            path.unlink()
        elif path.parent == studio:
            studio.mkdir(exist_ok=True)
            with path.open("xb") as f:
                f.write(data)
        else:
            tmp = path.with_name("SOUL.md.ds22.tmp")
            with tmp.open("xb") as f:
                f.write(data)
            tmp.replace(path)
    if a.remove and not a.dry_run and studio.is_dir() and not any(studio.iterdir()):
        studio.rmdir()
    print("Simulação" if a.dry_run else "Concluído", len(changes), "alterações")


if __name__ == "__main__":
    main()
