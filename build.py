#!/usr/bin/env python3
"""Lee el vault de Obsidian, inyecta un resumen en la app y publica copias.
Uso: python3 build.py   (no modifica index.html; escribe Desktop/DevHub.html y la copia del vault)"""
import json, re, datetime, os, shutil, pathlib
HERE = pathlib.Path(__file__).resolve().parent
VAULT = HERE.parent / 'alvaro-vault'
DH = VAULT / 'Dev Hub'

def lines_of(path):
    try: return path.read_text(encoding='utf-8').split('\n')
    except Exception: return []

log = [l[2:].strip() for l in lines_of(DH / 'Log diario.md') if l.startswith('- ')][-10:][::-1]
nxt, on = [], False
for l in lines_of(DH / 'Mejoras.md'):
    if l.startswith('## '): on = l.strip() == '## Siguiente (ordenado)'; continue
    if on and re.match(r'\d+\. ', l): nxt.append(re.sub(r'\*\*|\*', '', re.sub(r'^\d+\.\s*', '', l)).strip())
notes = [['Cerebro Dev', 'Dev Hub/00 Cerebro Dev.md'], ['Mejoras', 'Dev Hub/Mejoras.md'], ['Log diario', 'Dev Hub/Log diario.md'],
         ['Ruta 12 semanas', 'Dev Hub/Aprendizaje/Ruta 12 semanas.md'], ['Estudio GitHub', 'Dev Hub/Estudio GitHub y insignias.md'], ['Inicio', '00 Inicio.md']]
T = VAULT / 'Taller'
apr = [re.sub(r'^- ', '', l).strip() for l in lines_of(T / 'Cerebro' / 'Aprendizajes.md') if l.startswith('- 20')][-4:][::-1]
back = [re.sub(r'\*\*|\*', '', re.sub(r'^\d+\.\s*', '', l)).strip()[:110] for l in lines_of(T / 'Backlog.md') if re.match(r'\d+\. ', l)][:5]
data = {'taller': {'aprendizajes': apr, 'backlog': back}, 'built': datetime.date.today().isoformat(), 'vaultPath': str(VAULT), 'log': log, 'next': nxt[:8], 'notes': notes}

html = (HERE / 'index.html').read_text(encoding='utf-8')
new, n = re.subn(r'/\*VAULT\*/.*?/\*END\*/', lambda m: '/*VAULT*/const VAULT=' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + ';/*END*/', html, count=1, flags=re.S)
assert n == 1, 'marcador VAULT no encontrado'
for dest in (pathlib.Path.home() / 'Desktop' / 'DevHub.html', DH / 'App' / 'DevHub.html'):
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(new, encoding='utf-8')
print('ok:', len(log), 'entradas de log,', len(nxt), 'mejoras en cola')
