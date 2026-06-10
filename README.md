# AquaGuard — PCB Hardware

Carte électronique AquaGuard. Conçue sous **KiCad**, en cours de migration vers **Altium Designer**.

## Structure

```
aquaguard-clean/
├── hardware/
│   ├── kicad/        ← Projet source KiCad (.kicad_pcb, .kicad_sch, ...)
│   ├── altium/       ← Projet Altium (à venir après migration)
│   ├── footprints/   ← Empreintes custom (.kicad_mod)
│   └── symbols/      ← Symboles schématiques custom (.kicad_sym)
├── outputs/
│   ├── gerbers/      ← Fichiers Gerber + drill pour fabrication
│   ├── bom/          ← Bill of Materials (CSV)
│   └── docs/         ← PDFs schéma et routage PCB
└── scripts/          ← Scripts utilitaires Python
```

## Migration KiCad → Altium

1. Ouvrir Altium Designer
2. **File → Import Wizard** → sélectionner "KiCad PCB Project"
3. Pointer vers `hardware/kicad/aquaguard.kicad_pro`
4. Importer les footprints custom depuis `hardware/footprints/`
5. Importer les symboles custom depuis `hardware/symbols/`
6. Enregistrer le projet Altium dans `hardware/altium/`

## Composants notables

- ESP32-S3-MINI-1 (MCU WiFi)
- LoRa-E5 (module LoRaWAN)
- Quectel L80-R (GPS)

## Fabrication

Les fichiers Gerber de production se trouvent dans `outputs/gerbers/`.
Un ZIP prêt à envoyer au fab : `outputs/gerbers_aquaguard.zip`.
