import re

filepath = 'static/css/style.css'
with open(filepath, 'r', encoding='utf-8') as f:
    css = f.read()

btn_pattern = re.compile(r'\.equipo-btn\.([a-zA-Z0-9-]+)\s*\{[^}]*background:\s*(.*?);', re.DOTALL)
backgrounds = {m.group(1):m.group(2).strip() for m in btn_pattern.finditer(css)}

def replace_bg(m):
    team_id = m.group(1)
    # Don't touch special cases
    if team_id in ['carta-00', 'fwc', 'cc', 'mexico']:
        return m.group(0)
    
    # Handle user typos in their manual additions
    typo_map = {
        'cotedivoire': 'cote-divoire',
        'egypt': 'egipt',
        'congo-rd': 'congo-dr',
        'bosnia-and-herzegovina': 'bosnia',
        'turkey': 'turkiye'
    }
    
    actual_id = typo_map.get(team_id, team_id)
    
    if actual_id in backgrounds:
        return f"body.equipo-page-{actual_id} {{\n    background: {backgrounds[actual_id]};"
    return m.group(0)

new_css = re.sub(r'body\.equipo-page-([a-zA-Z0-9-]+)\s*\{\s*background:\s*(.*?);', replace_bg, css, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_css)
    
print("CSS updated perfectly")
