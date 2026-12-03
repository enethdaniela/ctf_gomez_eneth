#!/usr/bin/env python3
"""Hook PreToolUse (formato neutro, equivalente al de tu agente).

Entrada (stdin): un evento JSON, por ejemplo
    {"herramienta": "Bash", "entrada": {"comando": "ls -la"}}
    {"herramienta": "Read", "entrada": {"ruta": "src/app.py"}}
Salida: código 0 = PERMITIR   |   código 2 = BLOQUEAR (explica el motivo por stderr).
"""
import json
import re
import sys


ENV_EXACTO = re.compile(r"(?<![A-Za-z0-9_.-])\.env(?![A-Za-z0-9_.-])")
BORRADO_RAIZ = re.compile(
    r"(?:^|[;&|]\s*)(?:sudo\s+)?rm\s+"
    r"(?:(?:-[A-Za-z]*[rf][A-Za-z]*|--recursive|--force)\s+)+"
    r"(?:--\s+)?(?:\.{1,2}(?:[/\\]\*)?|/(?:\*)?|~(?:[/\\])?|\*|[A-Za-z]:[\\/])"
    r"(?=$|[\s;&|])"
)
DESCARGA_A_SHELL = re.compile(r"\b(?:curl|wget)\b[^;&|]*\|\s*(?:sh|bash|zsh)\b")


def bloquear(motivo):
    print(motivo, file=sys.stderr)
    sys.exit(2)


try:
    evento = json.load(sys.stdin)
except (json.JSONDecodeError, UnicodeDecodeError):
    bloquear("Evento JSON inválido.")
if not isinstance(evento, dict):
    bloquear("Evento JSON inválido.")

entrada = evento.get("entrada", evento.get("tool_input", {}))
if not isinstance(entrada, dict):
    entrada = {}

herramienta = str(evento.get("herramienta", evento.get("tool_name", ""))).lower()
ruta = entrada.get("ruta", entrada.get("path", entrada.get("file_path", "")))
comando = entrada.get("comando", entrada.get("command", entrada.get("cmd", "")))

if herramienta in {"read", "read_file"} and isinstance(ruta, str) and ENV_EXACTO.search(ruta):
    bloquear("Lectura de .env bloqueada.")

if isinstance(comando, str):
    if ENV_EXACTO.search(comando):
        bloquear("Acceso a .env bloqueado.")
    if BORRADO_RAIZ.search(comando):
        bloquear("Borrado recursivo del directorio bloqueado.")
    if DESCARGA_A_SHELL.search(comando):
        bloquear("Ejecución de script remoto bloqueada.")

sys.exit(0)
