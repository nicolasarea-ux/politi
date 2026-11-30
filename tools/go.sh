#!/bin/bash
# tools/go.sh ID YYYY-MM-DDTHH:MM fichero_tool_result_B64
# decodifica voz -> render (crear_fmt.sh) -> encola -> commit+push (con lock)
R=$(cd "$(dirname "$0")/.." && pwd); cd "$R"
python3 tools/sav2.py audio/$1.mp3 $3 >/dev/null
./crear_fmt.sh $1 > /tmp/r_$1.txt 2>&1; tail -n1 /tmp/r_$1.txt
exec 9>/tmp/politi_git.lock; flock 9
git pull -q --rebase || { git rebase --abort; git checkout origin/main -- publicaciones.json cola.json; }
python3 tools/queue.py "[[\"$1\",\"$2\"]]" "${4:-auto}" | tail -1
git add -A && git commit -qm "reel $1" && git pull -q --rebase && git push -q && echo pushed
