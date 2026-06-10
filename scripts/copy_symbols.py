import xml.etree.ElementTree as ET
import os

netlist_path = r'C:\Users\sylve\Documents\pcb\aquaguard\netlist.xml'
kicad_sym_path = r'C:\Users\sylve\AppData\Local\Programs\KiCad\10.0\share\kicad\symbols'
output_lib = r'C:\Users\sylve\Documents\pcb\aquaguard\aquaguard-sym.kicad_sym'

custom_libs = {
    '2026-05-17_18-40-01', 'ASMB-LTC3-0D335', 'CMT-13031-SMT',
    'LoRa-E5', 'TMAG5231B1DQDBZR', 'ZX62D-B-5PA8_30_'
}

tree = ET.parse(netlist_path)
root = tree.getroot()
needed = {}
for comp in root.findall('.//comp'):
    lib = comp.find('libsource')
    if lib is not None:
        l, p = lib.get('lib'), lib.get('part')
        if l not in custom_libs:
            if l not in needed:
                needed[l] = set()
            needed[l].add(p)

def extract_symbol(lib_file, sym_name):
    with open(lib_file, 'r', encoding='utf-8') as f:
        content = f.read()
    pattern = '(symbol "' + sym_name + '"'
    start = content.find(pattern)
    if start == -1:
        return None
    depth = 0
    i = start
    while i < len(content):
        if content[i] == '(':
            depth += 1
        elif content[i] == ')':
            depth -= 1
            if depth == 0:
                return content[start:i+1]
        i += 1
    return None

with open(output_lib, 'r', encoding='utf-8') as f:
    dest_content = f.read()

dest_content = dest_content.rstrip()
if dest_content.endswith(')'):
    dest_content = dest_content[:-1].rstrip()

added = []
skipped = []
for lib_name, parts in sorted(needed.items()):
    lib_file = os.path.join(kicad_sym_path, lib_name + '.kicad_sym')
    if not os.path.exists(lib_file):
        print('  [MANQUANT] ' + lib_name + '.kicad_sym introuvable')
        continue
    for sym_name in sorted(parts):
        if '(symbol "' + sym_name + '"' in dest_content:
            skipped.append(lib_name + ':' + sym_name)
            continue
        sym_block = extract_symbol(lib_file, sym_name)
        if sym_block:
            dest_content += '\n    ' + sym_block
            added.append(lib_name + ':' + sym_name)
        else:
            print('  [ERREUR] ' + sym_name + ' non trouve dans ' + lib_name)

dest_content += '\n)'

with open(output_lib, 'w', encoding='utf-8') as f:
    f.write(dest_content)

print('Ajoutes (' + str(len(added)) + '):')
for s in added:
    print('  + ' + s)
print('Deja presents (' + str(len(skipped)) + '):')
for s in skipped:
    print('  = ' + s)
print('Done.')