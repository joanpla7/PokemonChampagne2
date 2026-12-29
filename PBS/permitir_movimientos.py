import re

with open("moves.txt", encoding="utf-8") as f:
    moves = []
    for line in f:
        m = re.match(r"\s*\[(\w+)\]", line)
        if m:
            moves.append(m.group(1))
todos = ",".join(moves)

salida = []
with open("server_pokemon.txt", encoding="utf-8") as f:
    for line in f:
        m = re.match(r"(\s*moves\s*=\s*)", line, re.IGNORECASE)
        salida.append(m.group(1) + todos + "\n" if m else line)

with open("server_pokemon_todos.txt", "w", encoding="utf-8") as f:
    f.writelines(salida)