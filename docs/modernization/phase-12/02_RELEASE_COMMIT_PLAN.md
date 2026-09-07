# CURRENT — Phase 12D.1: candidato normalizado

Este suplemento tiene prioridad para el estado actual. El contenido anterior
conservado debajo es evidencia histórica de Phase 12/12A: sus expresiones
«actual», «vigente», índices vacíos, hashes y siguientes autorizaciones describen
aquellas ejecuciones, no sustituyen este suplemento ni autorizan repetir staging.

El propietario autorizó exactamente 26 eliminaciones de whitespace ordinario,
84 normalizaciones de EOF y seis conversiones de hard break Markdown a `<br>`.
No cambian palabras, funcionalidad, dependencias, rutas ni permisos. Se conservan
los 608 paths aprobados, las tres eliminaciones de producto y la exclusión de
SQLite/media/cache; no se repiten las 114 retiradas ni las 515 acciones originales.
Los cuatro documentos de manifiesto 01/02/03/04 reciben únicamente suplementos
de consistencia; no se reasigna autoría ni se borra la aprobación histórica.

La validación debe ejecutarse de nuevo sobre una materialización nueva del índice.
Los resultados efectivos, tree ID, blobs, modos y SHA-256 finales de los 608 archivos
se fijan exclusivamente en el manifiesto externo de Phase 12D.1, sin hashes
circulares de estos suplementos ni tree ID incrustado en documentación versionada.
Los PASS históricos no se presentan como una ejecución nueva.
RELEASE_SHA=NOT_YET_CREATED. RELEASE_COMMIT=NOT_YET_AUTHORIZED.
No commit/tag/push, historia, rotación externa ni despliegue quedan autorizados.

## Procedimiento vigente de Phase 12D.1

Los bloques ejecutables Phase 12A conservados debajo NO se deben ejecutar contra
este candidato: esperan un índice vacío, hashes anteriores y el escaneo sin
adjudicación. Permanecen como evidencia de aquella transacción, no como receta
vigente. La referencia de hashes normalizados es el suplemento CURRENT de 01.

El delta autorizado es exactamente 88 archivos normalizados más estos cuatro
manifiestos ya existentes. Se valida cada byte contra la transformación revisada
y cada suplemento contra su cuerpo histórico, se añade cada path literal y se
exige `git diff --cached --check` limpio, mismos 608 paths y mismos modos.
Después se materializa únicamente el nuevo índice en un temporal privado nuevo,
se instalan requirements/test.txt con los 57 pins Phase 5 y frontend con npm ci,
y se ejecuta scripts/preproduction_gate.sh completo sin modificarlo.
Migraciones, requirements, locks, fixtures y limiter deben conservar sus bytes.

El escáner dirigido original detecta primero todos los hallazgos. Solo después
se aplica la nueva adjudicación exacta TREE+BLOB+PATH+LINE+RULE a los tres fixtures,
si sus blobs coinciden con la revisión y comparación humana ya verificadas.
No se repite getpass, no se excluyen tests y no se ignora una regla global.
Se registran logs, hashes del build y resultados actuales fuera de Git.
Un fallo detiene la operación sin rollback destructivo ni corrección automática.

La elegibilidad para solicitar APPROVE_RELEASE_COMMIT depende exclusivamente
del manifiesto externo completo y de que el índice permanezca idéntico a él.
Esta documentación no declara por adelantado un PASS de esa validación.
La aprobación futura solo puede referirse al nuevo árbol validado.

---

## Registro histórico conservado íntegramente

# Phase 12A — Plan del release candidate integrado (NO ejecutado)

Fecha: 2026-09-06. Reemplaza el plan bloqueado de Phase 12; no crea historia.
COMMIT_PLAN=READY_FOR_STAGING_APPROVAL.
SAFE_RELEASE_COMPOSITION=YES; RC_HOLD=0; UNKNOWN_OWNER_DECISIONS=0.
INTEGRATED_SNAPSHOT_COMMIT=RECOMMENDED.
STAGING_EXECUTED=NO; INDEX_REMOVAL_EXECUTED=NO; COMMIT_EXECUTED=NO.
RELEASE_SHA=NOT_YET_CREATED; RELEASE_COMMIT=NOT_YET_AUTHORIZED.

## Estrategia y autoridad

Un futuro commit integrado:
**Freeze reviewed DiagnoSys modernization release candidate**

Backend, seguridad, servicios/API, frontend, tests y despliegue se desarrollaron
y verificaron como snapshot integrado. No fabricar commits históricos por fase
ni atribuir al agente los hunks preexistentes del usuario.

Los doce MIXED_PROVENANCE ahora aprobados se añaden COMPLETOS, exactamente como
sus hashes en 04 y 01. No hay staging parcial, separación de H02, restauración
de HEAD, reactivación de comentarios ni limpieza de formato. Se mantienen las
ausencias de celery.py y patient/templates/list_patient.html y el favicon actual.

Los bloques siguientes son un PROCEDIMIENTO FUTURO, NO una autorización vigente.
Ejecutarlos solo tras APPROVE_RC_STAGING_AND_INDEX_CLEANUP, en orden, deteniéndose
ante cualquier fallo. Esa aprobación permite preparar/probar el RC y retirar
las 114 entradas SOLO del índice; NO permite commit/tag/push ni producción.
No ejecutar git reset, restore, stash o clean para fabricar un worktree limpio.
No usar comandos amplios de staging, opciones force ni ignorar fallos para avanzar.
Si una operación falla a mitad, conservar el estado, informarlo y pedir dirección;
no hacer rollback destructivo ni eliminar archivos originales.

## Contrato de listas exactas

Fuente única: tablas vigentes de 01_RELEASE_CANDIDATE_FILE_MANIFEST.md,
complementadas por las 13 huellas inmutables de 04.

| Conjunto | Cantidad / definición |
| --- | --- |
| RELEASE_CANDIDATE_INCLUDE | 515 argumentos de archivo: 512 presentes + 3 eliminaciones |
| Base heredada sin diff | 96 paths explícitos, conservados sin volver a añadirlos |
| Árbol final | 608 archivos presentes, ningún path implícito |
| RELEASE_CANDIDATE_INDEX_REMOVE | 114: CACHE_METADATA 91 / SQLITE_LEGACY 1 / CLINICAL_MEDIA 22 |
| RELEASE_CANDIDATE_EXCLUDE | Las 114 entradas anteriores y toda la política local/sensible de 01 |
| RC_EXCLUDE en diff | 42, subconjunto de 114; las otras 72 también deben salir |
| RC_HOLD / decisiones pendientes | 0 / 0 |

Los argumentos de git add y git rm se resuelven desde esas listas de ARCHIVOS,
con --literal-pathspecs y --, nunca por directorio, glob ni inclusión global.
Las 22 rutas clínicas se resuelven solo en memoria desde git ls-files -z;
su pathset SHA-256 y el de las 114 entradas deben coincidir. Se captura la salida
de Git para no revelar nombres clínicos, incluso en errores. No imprimir el diff
completo de las eliminaciones de media ni listar filenames clínicos en evidencias.

Los cinco documentos phase-12 no incorporan hashes circulares. Al recibir la
siguiente aprobación se revisa que 01/02/03/04 sean exactamente el handoff Phase 12A,
sin ediciones intermedias no aprobadas; 00 mantiene su hash fijo. El preflight
captura hashes de TODOS los 608 archivos en un recibo fuera del repo, y los exige
durante toda la transacción. Una modificación documental posterior también
invalida el recibo: no se acepta ni se vuelve a añadir automáticamente.

## 0. Preflight futuro y recibo inmutable de entrada

Prerrequisitos: HEAD main/c45f19188b3b990dd2fb39a9387204199d6cf261, diff staged
vacío, mismos 13 hashes y tres ausencias, listas exactas y fuentes visibles.
Si cambia cualquier fuente/lock/migración o aparecen paths nuevos: STOP/revisión.
El índice real contiene 241 entradas: «INDEX_EMPTY» significa solo staged=0.

Python 3.13.15, Node 24.20.0/npm 11.19.0 son la plataforma ya observada, no una
recomendación de «latest». El Node preaprovisionado vive en /tmp: si desaparece,
STOP y aprovisionar explícitamente la misma versión; no usar un Node alternativo.
No instalar ni actualizar herramientas dentro del worktree original.

```bash
set -euo pipefail
export RC_REPO='/Users/shejo8511/Desktop/ProyectoDiagnoSys/DiagnoSys/exam_core'
export RC_BOOTSTRAP="$RC_REPO/.venv-phase5-verify/bin/python"
export RC_NODE='/tmp/diagnosys-phase10-node.K1J6kN/node-v24.20.0-darwin-x64/bin'
test -x "$RC_BOOTSTRAP"
test -x "$RC_NODE/node"
"$RC_BOOTSTRAP" -c 'import sys; assert sys.version_info[:3] == (3, 13, 15)'
test "$("$RC_NODE/node" --version)" = 'v24.20.0'
export RC_AREA="$(mktemp -d /tmp/diagnosys-rc-validation.XXXXXX)"
export RC_TREE="$RC_AREA/tree"
chmod 700 "$RC_AREA"
```

En una sola sesión bash futura, conservar RC_REPO/RC_BOOTSTRAP/RC_NODE/RC_AREA/
RC_TREE. Todos los bloques Python siguientes se ejecutan sin -O; sus asserts son
gates, no comentarios. RC_AREA es privado y recién creado; no reutilizar otro
temporal. El preflight solo lee fuente, índice y nombres privados de media, nunca
abre contenido clínico. El recibo no contiene nombres clínicos ni credenciales.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, json, os, re, stat, subprocess
from pathlib import Path
root = Path(os.environ["RC_REPO"])
area = Path(os.environ["RC_AREA"])
def git(*args, data=None):
    result = subprocess.run(["git", "-C", str(root), *args], input=data,
                            capture_output=True, check=False)
    allowed = (0, 1) if args[0] == "check-ignore" else (0,)
    assert result.returncode in allowed, "GIT_READ_FAILED"
    return result.stdout
def sha(data):
    return hashlib.sha256(data).hexdigest()
def path_hash(paths):
    return sha(("\0".join(sorted(paths)) + "\0").encode())
def forbidden(path):
    parts = Path(path).parts
    name = parts[-1].lower()
    return (
        path.startswith("/") or ".." in parts
        or any(p in {"media", "__pycache__", "node_modules", "dist", "build",
                     "coverage", "htmlcov", "venv", "env", ".git", ".pytest_cache",
                     ".mypy_cache", ".ruff_cache", ".cache", ".vite"} for p in parts)
        or any(p.startswith(".venv") or p.startswith("test_diagnosys") for p in parts)
        or name == ".ds_store" or name.startswith(".coverage")
        or (name.startswith(".env") and name != ".env.example")
        or name.endswith((".pyc", ".pyo", ".sqlite", ".sqlite3", ".db", ".pem",
                          ".key", ".crt", ".cer", ".p12", ".pfx", ".dump", ".bak"))
    )
head = git("rev-parse", "HEAD").decode().strip()
assert head == "c45f19188b3b990dd2fb39a9387204199d6cf261", "HEAD_CHANGED"
assert git("branch", "--show-current").decode().strip() == "main", "BRANCH_CHANGED"
assert not git("diff", "--cached", "--name-only", "-z"), "INDEX_NOT_CLEAN"
manifest = (root / "docs/modernization/phase-12/01_RELEASE_CANDIDATE_FILE_MANIFEST.md").read_text()
rows = []
for line in manifest.splitlines():
    cols = [p.strip() for p in line.strip("|").split("|")]
    if len(cols) == 6 and cols[4].startswith("RC_") and cols[0].startswith(chr(96)):
        rows.append({"path": cols[0].strip(chr(96)), "status": cols[1],
                     "decision": cols[4], "sha": cols[5].strip(chr(96))})
assert len(rows) == 557 and len({r["path"] for r in rows}) == 557, "MANIFEST_ROWS"
assert not any(r["decision"] == "RC_HOLD" for r in rows), "UNRESOLVED_HOLD"
include = [r for r in rows if r["decision"].startswith("RC_INCLUDE")]
assert len(include) == 515, "INCLUDE_COUNT"
assert sum(r["decision"] == "RC_INCLUDE_OWNER_APPROVED" for r in include) == 12
assert sum(r["decision"] == "RC_INCLUDE_OWNER_APPROVED_DELETION" for r in include) == 2
assert sum(r["decision"] == "RC_INCLUDE_OWNER_APPROVED_BINARY" for r in include) == 1
deleted = sorted(r["path"] for r in include if r["status"] == "D")
assert deleted == ["celery.py", "exam_core/celery.py", "patient/templates/list_patient.html"]
assert all(not os.path.lexists(root / p) for p in deleted), "DELETION_CHANGED"
base_section = manifest.split("## Contenido heredado sin cambios", 1)[1]
base = base_section.split(chr(96) * 3 + "text\n", 1)[1].split(chr(96) * 3, 1)[0].splitlines()
assert len(base) == len(set(base)) == 96, "BASE_COUNT"
present = {r["path"]: r for r in include if r["status"] != "D"}
expected = sorted(set(base) | set(present))
assert len(expected) == 608 and not set(base) & set(present), "FINAL_TREE_COUNT"
assert not any(forbidden(p) for p in expected), "EXCLUDED_ARTIFACT_IN_INCLUDE"
ignored = git("check-ignore", "--no-index", "--stdin", "-z",
              data=("\0".join(expected) + "\0").encode())
assert not ignored, "REQUIRED_SOURCE_IGNORED"
removal_section = manifest.split("## RELEASE_CANDIDATE_INDEX_REMOVE:", 1)[1].split("\n## ", 1)[0]
pattern = r"^\| " + chr(96) + r"([^" + chr(96) + r"]+)" + chr(96) + r" \| (CACHE_METADATA|SQLITE_LEGACY|CLINICAL_MEDIA) \| INDEX_ONLY_REMOVE \|$"
removal_rows = re.findall(pattern, removal_section, re.M)
assert len(removal_rows) == 114, "REMOVE_MANIFEST_COUNT"
nonclinical = sorted(p for p, cls in removal_rows if cls != "CLINICAL_MEDIA")
assert len(nonclinical) == 92
assert sum(cls == "CACHE_METADATA" for _, cls in removal_rows) == 91
assert [(p, cls) for p, cls in removal_rows if cls == "SQLITE_LEGACY"] == [("db.sqlite3", "SQLITE_LEGACY")]
assert all(p == "db.sqlite3" or Path(p).name == ".DS_Store"
           or ("__pycache__" in Path(p).parts and p.endswith((".pyc", ".pyo")))
           for p in nonclinical), "SOURCE_IN_REMOVE_ALLOWLIST"
tracked = set(git("ls-files", "-z").decode().split("\0")[:-1])
media = sorted(p for p in tracked if p.startswith("media/"))
assert len(media) == 22
assert path_hash(media) == "e45305e31ec62c323a0800a59e6c2c1df809ea6cc0bc85728828e40c1736d257", "MEDIA_PATHSET_CHANGED"
remove = sorted(nonclinical + media)
assert len(remove) == len(set(remove)) == 114
assert path_hash(remove) == "71610b0ea6a4129cae83940f9477d289418588949f44fde9af5b4e514eadf4ae", "REMOVE_PATHSET_CHANGED"
assert set(remove) <= tracked and not set(remove) & set(expected)
assert tracked - set(remove) - set(deleted) == set(base) | (set(present) & tracked)
untracked = set(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0")[:-1])
assert untracked == set(expected) - tracked and len(untracked) == 484, "UNREVIEWED_PATH"
approved_owner_hashes = {
    ".gitignore": "bd1e208f006a4a5069a0661a1266bfa3be6409f072ed8dbbc4f031baab6363a8",
    "company/templates/list_patient.html": "b4b4eaee71e2f508899d5cab727f713b27871f58f0b89deb60387f43e4d8a189",
    "exam/consumers.py": "6d3be74144e3b16ab1d1c0dd17c0295828cd9b7fec512a464e2880813c78f284",
    "exam/templates/reports/reportExam01.html": "eef4e20533eab7d6d36895e56c485dbcfaaa77b4c4eda8efe720e7a38130c728",
    "exam/templates/stream/listExams.html": "0514ea975be7ef97b0918d240666aabae80a5fee6f1c01becb87fc0471581687",
    "exam/templates/stream/streamExam.html": "4f5577a788b5e2edd35a67f8c164dd1cefc575d933cc71ce5070cb883a6ccc01",
    "exam/views.py": "c6e741295a9efc655b171380830ba53cf3e65a7816fb41441789599a10c86a25",
    "exam_core/settings.py": "313bd2600254054cb0cd46dc8a2ebbf0f8b444af2bf6df7ce971c23284c850bd",
    "exam_core/urls.py": "0b4cfa691c9ba7b7a921c096367d6b4c2ca03582a95989f83258534d0aa8a1f8",
    "patient/urls.py": "a014115484ac394e8cb27f48a163fe66e95563c4598ab69299047858b9d2d755",
    "patient/views.py": "699fe83e9923dda88afafcec730682800f2ad7a6062016c426aaa36dec3d7682",
    "user/templates/home.html": "8ffe9370913d776cdba55725a421a2d734d22536e721771d63b9443536ae2e21",
    "static/favicon.ico": "71c6e9b371e9e52c443208d398db2472569b34a2a6397eac01d405219c7889e8"
}
for path, digest in approved_owner_hashes.items():
    assert present[path]["sha"] == digest, "OWNER_MANIFEST_HASH_CHANGED"
    assert sha((root / path).read_bytes()) == digest, "OWNER_SNAPSHOT_CHANGED"
files = {}
for path in expected:
    entry = root / path
    info = entry.lstat()
    assert stat.S_ISREG(info.st_mode), "NON_REGULAR_SOURCE"
    content = entry.read_bytes()
    digest = sha(content)
    if path in present and present[path]["sha"] != "—":
        assert digest == present[path]["sha"], "APPROVED_FILE_CHANGED"
    elif path in base:
        assert content == git("show", "HEAD:" + path), "UNCHANGED_BASE_CHANGED"
    else:
        assert path.startswith("docs/modernization/phase-12/"), "UNHASHED_SOURCE"
    files[path] = {"sha256": digest, "mode": "100755" if info.st_mode & 0o111 else "100644"}
assert files["docs/modernization/phase-12/00_PRE_ACTION_BASELINE.md"]["sha256"] == "5a7483ec7487b60959a9e1622792e93fb82afd9047042e8f13ecd510156e8973"
state = {"head": head, "files": files, "actions": sorted(r["path"] for r in include),
         "deleted": deleted, "remove_nonclinical": nonclinical,
         "pre_index_paths_nonclinical": sorted(p for p in tracked if not p.startswith("media/"))}
# Local validation receipt outside the candidate; no clinical filenames or values.
(area / "approved-input.json").write_text(json.dumps(state, indent=2) + "\n")
print("PREFLIGHT_PASS include=515 present=608 remove=114 hold=0")
PY
```

## 1. Retirada SOLO del índice — 114 argumentos exactos

Este bloque es la PRIMERA mutación Git futura. No borrar SQLite/cache/media del
disco, no restaurar las 16 medias ya ausentes. No -f ni --ignore-unmatch.
Se conserva metadata de los paths locales y el hash SQLite durante la operación;
no se abre media. No remedia los blobs sensibles ya presentes en la historia.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, json, os, subprocess
from pathlib import Path
root, area = Path(os.environ["RC_REPO"]), Path(os.environ["RC_AREA"])
state = json.loads((area / "approved-input.json").read_text())
def read_git(*args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    assert r.returncode == 0, "GIT_READ_FAILED"
    return r.stdout
def digest(paths):
    return hashlib.sha256(("\0".join(sorted(paths)) + "\0").encode()).hexdigest()
assert read_git("rev-parse", "HEAD").decode().strip() == state["head"]
assert not read_git("diff", "--cached", "--name-only", "-z"), "STOP_EXISTING_STAGING"
tracked = read_git("ls-files", "-z").decode().split("\0")[:-1]
media = sorted(p for p in tracked if p.startswith("media/"))
assert sorted(p for p in tracked if not p.startswith("media/")) == state["pre_index_paths_nonclinical"]
assert len(media) == 22 and digest(media) == "e45305e31ec62c323a0800a59e6c2c1df809ea6cc0bc85728828e40c1736d257"
remove = sorted(state["remove_nonclinical"] + media)
assert len(remove) == 114 and digest(remove) == "71610b0ea6a4129cae83940f9477d289418588949f44fde9af5b4e514eadf4ae"
def local_metadata():
    result = {}
    for path in remove:
        try:
            info = (root / path).lstat()
            result[path] = (info.st_mode, info.st_size, info.st_mtime_ns, info.st_ino)
        except FileNotFoundError:
            result[path] = None
    return result
for path, expected in state["files"].items():
    entry = root / path
    assert entry.is_file() and not entry.is_symlink()
    assert hashlib.sha256(entry.read_bytes()).hexdigest() == expected["sha256"], "SOURCE_CHANGED_BEFORE_REMOVE"
assert all(not os.path.lexists(root / p) for p in state["deleted"])
before = local_metadata()
sqlite_before = hashlib.sha256((root / "db.sqlite3").read_bytes()).hexdigest()
# Exactly 114 literal file arguments. Capture all output to avoid clinical filename disclosure.
result = subprocess.run(["git", "-C", str(root), "--literal-pathspecs",
                         "rm", "--cached", "--", *remove], capture_output=True)
assert result.returncode == 0, "INDEX_REMOVE_FAILED_STOP_NO_FORCE"
assert local_metadata() == before, "LOCAL_METADATA_CHANGED"
assert hashlib.sha256((root / "db.sqlite3").read_bytes()).hexdigest() == sqlite_before
remaining = set(read_git("ls-files", "-z").decode().split("\0")[:-1])
assert remaining == set(tracked) - set(remove), "INDEX_REMOVE_SET_MISMATCH"
print("INDEX_ONLY_REMOVE_PASS count=114 local_preservation=PASS")
PY
```

## 2. Staging explícito de los 515 paths aprobados

El recibo contiene exactamente los 515 paths de la tabla RC_INCLUDE, no una
enumeración abierta del worktree. Los doce mixtos y el favicon entran completos.
Los tres paths D se añaden como eliminaciones ya existentes. Los 96 archivos
base permanecen en el índice; no necesitan staging ni cambios.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, json, os, subprocess
from pathlib import Path
root, area = Path(os.environ["RC_REPO"]), Path(os.environ["RC_AREA"])
state = json.loads((area / "approved-input.json").read_text())
def read_git(*args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    assert r.returncode == 0
    return r.stdout
assert read_git("rev-parse", "HEAD").decode().strip() == state["head"]
current = set(read_git("ls-files", "-z").decode().split("\0")[:-1])
assert current == set(state["pre_index_paths_nonclinical"]) - set(state["remove_nonclinical"])
for path, expected in state["files"].items():
    entry = root / path
    assert not entry.is_symlink() and entry.is_file(), "SOURCE_TYPE_CHANGED"
    assert hashlib.sha256(entry.read_bytes()).hexdigest() == expected["sha256"], "SOURCE_CHANGED"
    assert ("100755" if entry.stat().st_mode & 0o111 else "100644") == expected["mode"]
assert all(not os.path.lexists(root / p) for p in state["deleted"])
actions = state["actions"]
assert len(actions) == len(set(actions)) == 515
# Every argument is an exact file path from the reviewed table, including three deletions.
# Never stage a directory, glob, '.', '-A', '-u', '-p', or an intent-to-add placeholder.
result = subprocess.run(["git", "-C", str(root), "--literal-pathspecs",
                         "add", "--", *actions], capture_output=True)
assert result.returncode == 0, "EXPLICIT_STAGING_FAILED_STOP"
print("WHOLE_FILE_STAGING_PASS actions=515")
PY
```

## 3. Verificación del árbol staged, no solo del worktree

Se exige igualdad de conjuntos, bytes SHA-256 y permisos, stage=0 y ausencia de
symlinks/gitlinks inesperados. Al comparar EXACTAMENTE con los 608 paths permitidos,
no puede sobrevivir ninguno de los 114 excluidos ni introducirse un artefacto
ignorado. La denylist del preflight es adicional: no depende de .gitignore.
Se detecta staging parcial o cambios simultáneos del original.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, json, os, subprocess
from pathlib import Path
root, area = Path(os.environ["RC_REPO"]), Path(os.environ["RC_AREA"])
state = json.loads((area / "approved-input.json").read_text())
def git(*args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    assert result.returncode == 0, "STAGED_GIT_CHECK_FAILED"
    return result.stdout
assert git("rev-parse", "HEAD").decode().strip() == state["head"], "HEAD_CHANGED"
entries = {}
for item in git("ls-files", "--stage", "-z").split(b"\0"):
    if not item:
        continue
    metadata, raw_path = item.split(b"\t", 1)
    mode, oid, stage = metadata.decode().split()
    assert stage == "0" and mode in {"100644", "100755"}, "CONFLICT_OR_SPECIAL_ENTRY"
    path = raw_path.decode()
    assert path not in entries
    entries[path] = {"mode": mode, "blob": oid}
assert set(entries) == set(state["files"]) and len(entries) == 608, "STAGED_PATHSET_MISMATCH"
for path, entry in entries.items():
    expected = state["files"][path]
    content = git("cat-file", "blob", entry["blob"])
    assert hashlib.sha256(content).hexdigest() == expected["sha256"], "STAGED_BYTES_MISMATCH"
    assert entry["mode"] == expected["mode"], "STAGED_MODE_MISMATCH"
    assert (root / path).read_bytes() == content, "PARTIAL_OR_CHANGED_WORKTREE"
    entry["sha256"] = expected["sha256"]
# Creates only a Git tree object after authorization, never a commit/tag/ref.
tree = git("write-tree").decode().strip()
receipt = {"head": state["head"], "tree": tree, "files": entries}
(area / "staged-tree.json").write_text(json.dumps(receipt, indent=2) + "\n")
print("STAGED_TREE_PASS files=608 tree=" + tree)
PY
```

## 4. Materializar exactamente el índice en un temporal nuevo

git checkout-index copia el ÍNDICE aprobado, no HEAD ni un directorio de trabajo
arbitrario. El tree ID fija la entrada de pruebas; no es un release SHA ni commit.
Se verifican los 608 contenidos y modos ANTES de instalar dependencias.
No se copia .git, .env, venv, node_modules, SQLite ni media del worktree original.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, json, os, subprocess
from pathlib import Path
root, area = Path(os.environ["RC_REPO"]), Path(os.environ["RC_AREA"])
snapshot = json.loads((area / "staged-tree.json").read_text())
tree = area / "tree"
assert not tree.exists(), "DO_NOT_REUSE_VALIDATION_TREE"
current = subprocess.run(["git", "-C", str(root), "write-tree"], capture_output=True, check=True).stdout.decode().strip()
assert current == snapshot["tree"], "INDEX_CHANGED"
tree.mkdir()
result = subprocess.run(["git", "-C", str(root), "checkout-index", "--all",
                         "--prefix=" + str(tree) + os.sep], capture_output=True)
assert result.returncode == 0, "MATERIALIZATION_FAILED"
paths = {str(p.relative_to(tree)) for p in tree.rglob("*") if p.is_file() or p.is_symlink()}
assert paths == set(snapshot["files"]) and not (tree / ".git").exists()
for path, entry in snapshot["files"].items():
    target = tree / path
    assert not target.is_symlink() and target.is_file()
    assert hashlib.sha256(target.read_bytes()).hexdigest() == entry["sha256"]
    assert ("100755" if target.stat().st_mode & 0o111 else "100644") == entry["mode"]
print("EXACT_INDEX_MATERIALIZATION_PASS files=608")
PY
```

## 5–7. Backend, frontend y gates sobre RC_TREE

No se ejecuta ningún gate desde RC_REPO. Los entornos Python/auditor/caches quedan
en RC_AREA/tools, fuera de la fuente materializada. npm ci instala únicamente en
RC_TREE/frontend desde su lock; no npm install, audit fix, upgrade ni regeneración
de locks. Se exige 57/57 pins Python. pip 26.2 y pip-audit 2.10.1 son herramientas
localmente observadas; auditar fresh runtime, no el venv original.

El subproceso usa entorno limpio: sin PYTHONPATH, PYTHONHOME, PYTEST_ADDOPTS,
NODE_OPTIONS, DATABASE_URL ni configuración/secrets productivos heredados.
El password y key mostrados son solo fixtures sintéticos locales. Si PostgreSQL
no acepta ese fixture, STOP; usar únicamente el contrato existente del cluster
aislado y no cambiar autenticación ni reutilizar un secreto productivo.

Prerrequisitos locales: PostgreSQL 17.11 en localhost:5434, los DOS DB de prueba
ausentes antes de empezar y Docker con el digest Nginx ya aprovisionado.
No borrar un DB preexistente para superar el gate. No conectar a diagnosysdb.
No ejecutar suites DB en paralelo. El gate crea/retira solo su DB sintético nuevo;
pytest usa exclusivamente test_diagnosys_phase2. Si falta cualquier requisito,
STOP; no hacer despliegue, pull de otra imagen ni cambio de infraestructura.

```bash
mkdir -p "$RC_AREA/tools/tmp"
env -i \
  PATH="$RC_NODE:$PATH" \
  RC_REPO="$RC_REPO" RC_AREA="$RC_AREA" RC_TREE="$RC_TREE" \
  RC_BOOTSTRAP="$RC_BOOTSTRAP" \
  TMPDIR="$RC_AREA/tools/tmp" \
  PIP_CACHE_DIR="$RC_AREA/tools/pip-cache" PIP_CONFIG_FILE=/dev/null \
  npm_config_cache="$RC_AREA/tools/npm-cache" NPM_CONFIG_USERCONFIG=/dev/null \
  PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
  /bin/bash --noprofile --norc <<'RC_GATE'
set -euo pipefail
cd "$RC_TREE"
test "$(node --version)" = 'v24.20.0'
test "$(npm --version)" = '11.19.0'
"$RC_BOOTSTRAP" -m venv "$RC_AREA/tools/runtime"
"$RC_BOOTSTRAP" -m venv "$RC_AREA/tools/audit"
export PYTHON_BIN="$RC_AREA/tools/runtime/bin/python"
export PIP_AUDIT_BIN="$RC_AREA/tools/audit/bin/pip-audit"
"$PYTHON_BIN" -m pip install 'pip==26.2'
"$PYTHON_BIN" -m pip install -r "$RC_TREE/requirements/test.txt"
"$RC_AREA/tools/audit/bin/python" -m pip install 'pip-audit==2.10.1'
"$PYTHON_BIN" - <<'PY'
import importlib.metadata as md, json, os, re, subprocess, sys
from pathlib import Path
assert sys.version_info[:3] == (3, 13, 15)
tree = Path(os.environ["RC_TREE"])
pins = dict(re.findall(r"^([A-Za-z0-9_.-]+)==([^\s;]+)", (tree / "requirements/phase5.lock.txt").read_text(), re.M))
assert len(pins) == 57
assert all(md.version(name) == version for name, version in pins.items()), "LOCK_MISMATCH"
versions = {"python": sys.version.split()[0], "python_lock": pins,
            "pip": md.version("pip"), "pip_audit": "2.10.1",
            "node": subprocess.check_output(["node", "--version"], text=True).strip(),
            "npm": subprocess.check_output(["npm", "--version"], text=True).strip(),
            "postgresql_expected": "17.11",
            "nginx_image": "nginx@sha256:dc5069ad14f19660b141b21236140b91656bf89bbc3e2417c70ae650cd66104c"}
(Path(os.environ["RC_AREA"]) / "versions.json").write_text(json.dumps(versions, indent=2) + "\n")
print("FRESH_PYTHON_LOCK_PASS 57/57")
PY
(
  cd "$RC_TREE/frontend"
  npm ci
) 2>&1 | tee "$RC_AREA/npm-ci.log"

export DJANGO_SETTINGS_MODULE=exam_core.settings_test
export TEST_DB_NAME=test_diagnosys_phase2
export TEST_DB_USER=shejo8511
export TEST_DB_PASSWORD=phase12a-local-test-synthetic-only
export TEST_DB_HOST=localhost
export TEST_DB_PORT=5434
export TEST_DJANGO_SECRET_KEY=phase12a-rc-test-synthetic-non-secret-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
export PGPASSWORD="$TEST_DB_PASSWORD"
for executable in psql createdb dropdb docker; do
  command -v "$executable" >/dev/null
done
pg_version="$(psql -X -h localhost -p 5434 -U "$TEST_DB_USER" -d postgres -Atc 'SHOW server_version')"
[[ "$pg_version" == 17.11* ]]
test "$(psql -X -h localhost -p 5434 -U "$TEST_DB_USER" -d postgres -Atc \
  "SELECT count(*) FROM pg_database WHERE datname IN ('test_diagnosys_phase2', 'test_diagnosys_phase9_fresh')")" = 0
docker image inspect \
  'nginx@sha256:dc5069ad14f19660b141b21236140b91656bf89bbc3e2417c70ae650cd66104c' \
  >/dev/null
bash "$RC_TREE/scripts/preproduction_gate.sh" 2>&1 | tee "$RC_AREA/preproduction.log"
test "$(psql -X -h localhost -p 5434 -U "$TEST_DB_USER" -d postgres -Atc \
  "SELECT count(*) FROM pg_database WHERE datname IN ('test_diagnosys_phase2', 'test_diagnosys_phase9_fresh')")" = 0
RC_GATE
```

preproduction_gate.sh ya engloba todos los pasos 5–7 y evita duplicarlos:

| Validación en el candidato | Criterio de aceptación |
| --- | --- |
| migrate/check PostgreSQL fresco | Solo test_diagnosys_phase9_fresh creado por el gate |
| tests/audit + rate_limit + deployment | Baseline esperado 133 PASS |
| Characterization | 52 PASS |
| Security baseline --runxfail | 88 PASS; ninguna xfail usada para ocultar un fallo |
| Security hardening | 20 PASS |
| Suite completa backend | 388 PASS; registrar número/tiempo realmente obtenidos |
| Django check / drift | PASS / No changes detected |
| Deploy check | Solo W005/W021, límites externos históricos documentados |
| pip check / pip-audit | PASS; sin vulnerabilidades conocidas |
| Frontend typecheck / lint / tests / build | PASS; baseline esperado 146 tests |
| npm audit --audit-level=high | PASS, Critical/High=0; registrar también el total |
| Security / preproduction gate | DIAGNOSYS_SECURITY_GATE=PASS / PREPRODUCTION_AUTOMATED_GATE=PASS |
| Proxy Nginx/smoke | Solo fixture sintético HTTP local; no equivale a TLS real |
| Hashes protegidos | Migraciones y limiter sin cambios |

Los conteos son expectativas del baseline, NO resultados Phase 12A. Revisar los
logs reales, no marcar PASS por haber iniciado el comando. Si cambian advertencias,
conteos, dependencias o cualquier resultado, STOP/investigar antes de commit.
El warning histórico de makemigrations tras retirar pytest su DB no se convierte
en permiso para usar SQLite o diagnosysdb. Mantener 0 escrituras sobre datos/
schema runtime, SQLite legacy y media real. Conservar evidencia privada de
preservación antes/después; no exportar ni volver a abrir media clínica.
La ejecución puede tardar: informar avances sin correr suites DB simultáneas.

## 8. Revalidar migraciones y huellas protegidas

Además del gate, comparar el candidato con la tabla histórica conservada en 03:
nueve migraciones protegidas + audit 0001, requirements, package/lock, limiter,
sus cuatro tests y models. No regenerar migraciones ni formatear para pasar.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, os, re
from pathlib import Path
tree = Path(os.environ["RC_TREE"])
record = (tree / "docs/modernization/phase-12/03_RELEASE_ARTIFACT_MANIFEST.md").read_text()
pattern = r"^\| " + chr(96) + r"([^" + chr(96) + r"]+)" + chr(96) + r" \| " + chr(96) + r"([0-9a-f]{64})" + chr(96)
expected = dict(re.findall(pattern, record, re.M))
migrations = {p: h for p, h in expected.items() if "/migrations/" in p}
assert len(migrations) == 10, "EXPECTED_9_PLUS_AUDIT_MIGRATIONS"
for path, digest in expected.items():
    assert hashlib.sha256((tree / path).read_bytes()).hexdigest() == digest, "PROTECTED_HASH_MISMATCH"
print("PROTECTED_HASHES_PASS migrations=9+1 requirements/frontend/limiter=PASS")
PY
```

## 9. Secret scan del candidato staged

gitleaks/trufflehog no están aprovisionados actualmente; no se afirma que hayan
pasado. Este escaneo stdlib reproducible revisa los 608 blobs permitidos:
literal SECRET_KEY histórico comparado SOLO en memoria, claves privadas, tokens
de alta confianza, URLs con credenciales y asignaciones Python sensibles.
No imprime valores ni líneas fuente; solo path permitido, línea y regla.

Alcance explícito: detección dirigida, no prueba exhaustiva de ausencia de secretos,
escaneo de toda la historia, revocación ni rotación externa. Un hallazgo (incluso
un posible fixture) detiene el paso para clasificación humana documentada; no
auto-allowlist, no silenciamiento, no sustitución automática de snapshots.
Si se necesita un scanner adicional, acordar su aprovisionamiento/versionado
antes de modificar dependencias o herramientas del repo.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import ast, hashlib, json, os, re, subprocess
from pathlib import Path
root, area = Path(os.environ["RC_REPO"]), Path(os.environ["RC_AREA"])
snapshot = json.loads((area / "staged-tree.json").read_text())
def git(*args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    assert result.returncode == 0
    return result.stdout
assert git("write-tree").decode().strip() == snapshot["tree"], "INDEX_CHANGED"
historical = ast.parse(git("show", "HEAD:exam_core/settings.py").decode())
old_keys = []
for node in ast.walk(historical):
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SECRET_KEY" for t in node.targets):
        if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            old_keys.append(node.value.value.encode())
assert old_keys, "HISTORICAL_SECRET_REFERENCE_NOT_RESOLVED"
patterns = {
    "PRIVATE_KEY": rb"(?m)^-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----",
    "AWS_ACCESS_ID": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "GITHUB_TOKEN": rb"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})\b",
    "JWT": rb"\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\b",
    "CREDENTIAL_URL": rb"(?i)\b(?:postgres(?:ql)?|mysql|redis|https?)://[^\s/:@]+:[^\s/@]+@",
}
findings = []
for path, entry in snapshot["files"].items():
    data = git("cat-file", "blob", entry["blob"])
    assert hashlib.sha256(data).hexdigest() == entry["sha256"]
    for key in old_keys:
        if key in data:
            findings.append({"path": path, "line": data[:data.index(key)].count(b"\n") + 1,
                             "rule": "HISTORICAL_SECRET_LITERAL"})
    for rule, pattern in patterns.items():
        for match in re.finditer(pattern, data):
            findings.append({"path": path, "line": data[:match.start()].count(b"\n") + 1, "rule": rule})
    if path.endswith(".py"):
        parsed = ast.parse(data, filename=path)
        for node in ast.walk(parsed):
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str) and node.value.value:
                for target in node.targets:
                    if isinstance(target, ast.Name) and re.search(r"(?:^|_)(?:SECRET_KEY|PASSWORD|API_KEY|TOKEN|CLIENT_SECRET)$", target.id):
                        findings.append({"path": path, "line": node.lineno, "rule": "CREDENTIAL_LITERAL_REVIEW"})
# No matched values, source lines, historical secret, or clinical names are printed.
report = {"tree": snapshot["tree"], "scope": "608 staged blobs; targeted scan, not full history",
          "status": "REVIEW_REQUIRED" if findings else "CLEAR", "findings": findings}
(area / "secret-scan.json").write_text(json.dumps(report, indent=2) + "\n")
for item in findings:
    print(item["path"], item["line"], item["rule"])
assert not findings, "SECRET_SCAN_REVIEW_REQUIRED_STOP"
print("TARGETED_SECRET_SCAN=CLEAR")
PY
```

## 10. Whitespace y consistencia del diff staged

```bash
git -C "$RC_REPO" diff --cached --check
```

Cualquier error detiene la preparación. Puede detectar whitespace legacy incluido
en snapshots aprobados: NO repararlo automáticamente, dividir hunks, cambiar el
hash aprobado ni desactivar el check. Reportar ubicación no sensible y pedir
decisión explícita; READY_FOR_STAGING_APPROVAL no promete que este gate vaya a pasar.

## 11. Manifiesto final del índice validado

Revisar los logs, pruebas, audit y preservación local antes de ejecutar este cierre.
Capturar evidencia externa privada de versiones, conteos, tiempos y exit codes
reales. Las escrituras permitidas de prueba fueron solo temporales/DB sintéticos;
no hubo cambio de runtime/source. Revisar también que cualquier archivo generado
fuera de los 608 sea solo un derivado esperado (node_modules, dist o cache de
tests); nunca añadirlo al índice. Los 608 originales deben seguir byte-idénticos.

El recibo final vive FUERA del candidato para evitar autorreferencia. Registra
tree ID, HEAD, path/blob/mode/SHA-256 de los 608 archivos, versiones, hash del log,
alcance del secret scan y hashes del build. No incorpora media, SQLite, secretos
ni RELEASE_SHA ficticio. Si se decide versionar nueva evidencia documental,
eso cambia el árbol: requiere revisión y renovar la validación correspondiente,
no añadirla después fingiendo que fue probada.

```bash
"$RC_BOOTSTRAP" - <<'PY'
import hashlib, json, os, re, subprocess
from pathlib import Path
root, area, tree = (Path(os.environ[k]) for k in ("RC_REPO", "RC_AREA", "RC_TREE"))
snapshot = json.loads((area / "staged-tree.json").read_text())
def git(*args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    assert result.returncode == 0, "FINAL_GIT_CHECK_FAILED"
    return result.stdout
assert git("rev-parse", "HEAD").decode().strip() == snapshot["head"], "HEAD_CHANGED"
assert git("write-tree").decode().strip() == snapshot["tree"], "INDEX_CHANGED_REVALIDATE"
for path, expected in snapshot["files"].items():
    for base in (tree, root):
        entry = base / path
        assert entry.is_file() and not entry.is_symlink(), "SOURCE_TYPE_CHANGED"
        assert hashlib.sha256(entry.read_bytes()).hexdigest() == expected["sha256"], "SOURCE_CHANGED_REVALIDATE"
        assert ("100755" if entry.stat().st_mode & 0o111 else "100644") == expected["mode"]
assert all(not os.path.lexists(tree / p) and not os.path.lexists(root / p)
           for p in ("celery.py", "exam_core/celery.py", "patient/templates/list_patient.html"))
log = (area / "preproduction.log").read_text()
log = re.sub(r"\x1b\[[0-9;]*m", "", log)
assert "PREPRODUCTION_AUTOMATED_GATE=PASS" in log and "DIAGNOSYS_SECURITY_GATE=PASS" in log
assert "388 passed" in log and "146 passed" in log, "REVIEW_ACTUAL_TEST_COUNTS"
secret = json.loads((area / "secret-scan.json").read_text())
assert secret["tree"] == snapshot["tree"] and secret["status"] == "CLEAR"
git("diff", "--cached", "--check")
versions = json.loads((area / "versions.json").read_text())
artifacts = {}
for path in sorted((tree / "frontend/dist").rglob("*")):
    if path.is_file():
        artifacts[str(path.relative_to(tree))] = hashlib.sha256(path.read_bytes()).hexdigest()
assert artifacts, "NO_FRONTEND_BUILD"
output = dict(snapshot, release_sha="NOT_YET_CREATED", validation="STAGED_CANDIDATE_PASS",
              versions=versions, frontend_build_sha256=artifacts,
              secret_scan_scope=secret["scope"],
              preproduction_log_sha256=hashlib.sha256((area / "preproduction.log").read_bytes()).hexdigest(),
              commit_authorized=False)
(area / "final-staged-manifest.json").write_text(json.dumps(output, indent=2) + "\n")
print("FINAL_STAGED_MANIFEST_READY files=608 tree=" + snapshot["tree"])
print("NEXT=REQUEST_RELEASE_COMMIT_APPROVAL STOP")
PY
```

El árbol del índice debe seguir teniendo el mismo tree ID hasta la posterior
aprobación de commit. Cualquier cambio de índice/fuente invalida la evidencia;
no usar el manifiesto de un árbol para aprobar otro.

## 12. Solicitar aprobación de COMMIT y detenerse

Solo si todos los checks anteriores son PASS, presentar tree ID, conteos,
manifiesto final, resultados actuales y límites externos, y solicitar aprobación
explícita del único release commit integrado. NO ejecutar commit en la ejecución
de staging. Tampoco tags/push/rotación/rewrite/DNS/TLS/deployment.

## Estado al cerrar Phase 12A (este documento)

Solo se preparó y revisó este procedimiento; NINGÚN bloque anterior fue ejecutado.
HEAD sin cambios; staged=0; git add, git rm --cached, commit, tag, push y rewrite=0.
Siguiente acción del usuario: APPROVE_RC_STAGING_AND_INDEX_CLEANUP.
Después de entregar Phase 12A: STOP, no continuar automáticamente.
