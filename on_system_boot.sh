#!/bin/bash
export DISPLAY=:0

cd /home/enzo-ferigolo/wpp-automation || exit 1

today_start=$(date -d "$(date "+%Y-%m-%d")" +%s)

# Get the last modification time of the file in seconds
file_mod=$(stat -c %Y /home/enzo-ferigolo/wpp-automation/logs.txt)

if [[ "$file_mod" -lt "$today_start" ]] && zenity --question --title="Confirme" --text="Rodar automação do WhatsApp?" --timeout=15 ; then
    
    /home/enzo-ferigolo/.pyenv/shims/uv sync && /home/enzo-ferigolo/.pyenv/shims/uv run src/main.py > ./logs.txt 2>&1
    
fi