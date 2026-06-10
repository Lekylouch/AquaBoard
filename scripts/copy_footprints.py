import xml.etree.ElementTree as ET
import os
import shutil

netlist_path = r'C:\Users\sylve\Documents\pcb\aquaguard\netlist.xml'
kicad_fp_path = r'C:\Users\sylve\AppData\Local\Programs\KiCad\10.0\share\kicad\footprints'
mylibrary_path = r'C:\Users\sylve\Downloads\Parts\mylibrary.pretty'
output_dir = r'C:\Users\sylve\Documents\pcb\aquaguard\aquaguard-footprints.pretty'

# Creer le dossier de destination
os.makedirs(output_dir, exist_ok=True)

# Lire les empreintes depuis le netlist
tree = ET.parse(netlist_path)
root = tree.getroot()
needed = {}
for comp in root.findall('.//comp'):
    fp = comp.find('footprint')
    if fp is not None and fp.text and fp.text.strip():
        parts = fp.text.strip().split(':')
        if len(parts) == 2:
            lib, mod = parts
            if lib not in needed:
                needed[lib] = set()
            needed[lib].add(mod)

print('Empreintes a copier:')
for lib, mods in sorted(needed.items()):
    for m in sorted(mods):
        print('  ' + lib + ':' + m)

added = []
skipped = []
errors = []

for lib_name, mods in sorted(needed.items()):
    # Determiner le dossier source
    if lib_name == 'mylibrary':
        src_dir = mylibrary_path
    else:
        src_dir = os.path.join(kicad_fp_path, lib_name + '.pretty')

    if not os.path.exists(src_dir):
        errors.append('[MANQUANT] ' + lib_name + '.pretty introuvable')
        continue

    for mod_name in sorted(mods):
        src_file = os.path.join(src_dir, mod_name + '.kicad_mod')
        dst_file = os.path.join(output_dir, mod_name + '.kicad_mod')

        if os.path.exists(dst_file):
            skipped.append(lib_name + ':' + mod_name)
            continue

        if not os.path.exists(src_file):
            errors.append('[ERREUR] ' + mod_name + '.kicad_mod non trouve dans ' + lib_name)
            continue

        shutil.copy2(src_file, dst_file)
        added.append(lib_name + ':' + mod_name)

print('')
print('Ajoutes (' + str(len(added)) + '):')
for s in added:
    print('  + ' + s)
print('Deja presents (' + str(len(skipped)) + '):')
for s in skipped:
    print('  = ' + s)
if errors:
    print('Erreurs (' + str(len(errors)) + '):')
    for e in errors:
        print('  ! ' + e)
print('')
print('Done. Lib sauvegardee dans:')
print('  ' + output_dir)