"""Dev Studio 2.4 — edição pública para Python 3.10+."""
import argparse
from pathlib import Path

BASE_TEAM = """# Dev Studio 2.2 · edição pública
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
BASE_MARK = "<!-- dev-studio-public-2.2 -->"
TEAM = BASE_TEAM.replace("2.2", "2.4") + """Para design, leia visual/FLUXO.md. Atlas inventaria ações, Pixel desenha e Scout revisa.
Peça aprovação antes do HTML e autorização separada antes de alterar o produto.
"""
MARK = "<!-- dev-studio-public-2.4 -->"
FILES = {"TEAM.md": TEAM, "PROJECT.md": "# Projeto\nObjetivo, stack e restrições\n",
         "TASK.md": "# Tarefa\nObjetivo, escopo e critérios de aceite\n",
         "HANDOFF.md": "# Retomada\nDecisão, evidência, pendências e próximo passo\n"}
for role, body in ROLES.items():
    FILES[f"{role}.md"] = f"# {role.title()}\n{body}\n"
FILES["AGENTS.md"] = f"{MARK}\nLeia TEAM.md e comece por atlas.md. Consulte os outros perfis sob demanda.\n"


LEGACY = {
    "TEAM.md": BASE_TEAM,
    "AGENTS.md": FILES["AGENTS.md"].replace(MARK, BASE_MARK),
}
MODULES = (
    "FLUXO.md", "auditar.mjs", "desenhar.mjs", "acoes.json", "exemplos/catalogo.json",
    "guias/produto-24.md", "guias/cobertura-24.md", "guias/ux-review.md",
    "guias/design-handoff.md", "guias/rapid-prototyping.md", "guias/user-flow.md",
    "guias/visual-regression.md", "guias/wireframing.md",
)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path, help="Caminho do projeto")
    p.add_argument("--novo", action="store_true", help="Criar uma pasta nova com um catálogo de exemplo")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--remove", action="store_true")
    p.add_argument("--bots", type=Path, help="Diretório de bots existentes do Orca")
    a = p.parse_args()
    if a.novo and (a.remove or a.bots):
        p.error("Use --novo sozinho ou com --dry-run.")
    project = a.project.expanduser()
    if a.novo and (project.exists() or project.is_symlink()):
        p.error("A pasta já existe. Escolha outro nome ou instale sem --novo.")
    root = project.resolve()
    if not a.novo and not root.is_dir():
        p.error("Escolha uma pasta de projeto.")
    studio = root / ".dev-studio"
    changes = {}
    if a.novo:
        demo = Path(__file__).resolve().parent / "modulos/exemplos/catalogo.html"
        if not demo.is_file():
            p.error("Extraia o ZIP inteiro para criar o exemplo.")
        changes[root / "index.html"] = demo.read_bytes()
    originals = {}
    files = FILES.copy()
    for name in MODULES:
        src = Path(__file__).resolve().parent / "modulos" / name
        if not src.is_file():
            p.error(f"Pacote incompleto. Extraia o ZIP inteiro. Falta {name}")
        files["visual/" + name] = src.read_text(encoding="utf-8")
    if (studio.exists() and not studio.is_dir()) or studio.resolve() != studio or studio.is_symlink():
        p.error("Diretório redirecionado.")
    owner = studio / "AGENTS.md"
    if studio.is_dir() and any(studio.iterdir()) and (
            owner.is_symlink() or not owner.is_file() or owner.read_bytes() not in (FILES["AGENTS.md"].encode(), LEGACY["AGENTS.md"].encode())):
        p.error("Pasta existente sem identificação desta edição. Nenhuma alteração.")
    for folder in (studio / "visual", studio / "visual/guias", studio / "visual/exemplos"):
        if folder.is_symlink() or folder.resolve() != folder or (folder.exists() and not folder.is_dir()):
            p.error(f"Pasta inválida: {folder}")
    for name, body in files.items():
        path = studio / name
        if path.is_symlink() or path.resolve() != path:
            p.error(f"Caminho redirecionado: {path}")
        data = body.encode()
        if path.exists():
            if not path.is_file() or path.stat().st_nlink != 1:
                p.error(f"Arquivo inválido: {path}")
            originals[path] = path.read_bytes()
            if name in LEGACY and originals[path] == LEGACY[name].encode():
                changes[path] = None if a.remove else data
                continue
            if originals[path] != data:
                if a.remove or (name not in LEGACY and not name.startswith("visual/")):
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
            if path in originals:
                p.error(f"Perfil sobreposto: {path}")
            old = originals[path] = path.read_bytes()
            legacy = f"\n\n{BASE_MARK}\n{BASE_TEAM}\n{body}\n{BASE_MARK}\n".encode()
            if BASE_MARK.encode() in old:
                if not old.endswith(legacy) or old.count(BASE_MARK.encode()) != 2 or MARK.encode() in old:
                    p.error(f"Bloco anterior personalizado preservado: {path}")
                old = old[:-len(legacy)]
                if a.remove:
                    changes[path] = old
                    continue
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
    if a.novo and not a.dry_run:
        root.mkdir(parents=True, exist_ok=False)
    for path, data in changes.items():
        print("Remover" if data is None else "Gravar", path)
        if a.dry_run:
            continue
        if path in originals and path.read_bytes() != originals[path]:
            p.error(f"Alteração concorrente: {path}")
        if data is None:
            path.unlink()
        elif path not in originals:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as f:
                f.write(data)
        else:
            tmp = path.with_name(path.name + ".ds24.tmp")
            with tmp.open("xb") as f:
                f.write(data)
            tmp.replace(path)
    if a.remove and not a.dry_run:
        for folder in (studio / "visual/guias", studio / "visual/exemplos", studio / "visual", studio):
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()
    if a.novo and not a.dry_run:
        print("Abra no navegador:", root / "index.html")
        print("Abra no Orca:", root)
    print("Simulação" if a.dry_run else "Concluído", len(changes), "alterações")


if __name__ == "__main__":
    main()
