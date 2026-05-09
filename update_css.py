import re
import os

filepath = 'static/css/style.css'

with open(filepath, 'r', encoding='utf-8') as f:
    css = f.read()

btn_pattern = re.compile(r'\.equipo-btn\.([a-zA-Z0-9-]+)\s*\{[^}]*background:\s*(.*?);', re.DOTALL)
backgrounds = {m.group(1):m.group(2).strip() for m in btn_pattern.finditer(css)}

blocks = []
blocks.append("""/* --- FONDO POR DEFECTO --- */
body[class^="equipo-page-"] {
    background: linear-gradient(to right, #E9E4F0, #D3CCE3);
    min-height: 100vh;
}""")

for team_id, bg in backgrounds.items():
    if team_id == "hover": continue
    if team_id == "carta-00":
        blocks.append("/* --- CARTA 00 --- */\nbody.equipo-page-carta-00 {\n    background: linear-gradient(135deg, #fde047, #f59e0b);\n    --sticker-bg: #fffbeb;\n    --sticker-num-color: #d97706;\n    --sticker-conseguida-bg: #b45309;\n    --sticker-conseguida-num: #ffffff;\n}")
    elif team_id == "fwc":
        blocks.append("/* --- FWC --- */\nbody.equipo-page-fwc {\n    background: linear-gradient(135deg, #1f2937, #000000);\n    --sticker-bg: #374151;\n    --sticker-num-color: #fcd34d;\n    --sticker-conseguida-bg: #d97706;\n    --sticker-conseguida-num: #ffffff;\n}")
    elif team_id == "cc":
        blocks.append("/* --- COCA COLA --- */\nbody.equipo-page-cc {\n    background: linear-gradient(to right, #DC281E, #F00000);\n    --sticker-bg: #ffffff;\n    --sticker-num-color: #DC281E;\n    --sticker-conseguida-bg: #000000;\n    --sticker-conseguida-num: #ffffff;\n}")
    else:
        blocks.append(f"/* --- {team_id.upper()} --- */\nbody.equipo-page-{team_id} {{\n    background: {bg};\n    --sticker-bg: rgba(255, 255, 255, 0.8);\n    --sticker-num-color: #047857;\n    --sticker-conseguida-bg: #10b981;\n    --sticker-conseguida-num: #ffffff;\n}}")

new_section = "\n\n".join(blocks)
idx = css.find("/* --- FONDO POR DEFECTO --- */")
if idx != -1:
    css = css[:idx] + new_section
else:
    css += "\n\n" + new_section

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(css)

print("Actualización completada!")
