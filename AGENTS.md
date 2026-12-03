# AGENTS.md - Convencions del projecte colla.lab

## Idioma
- Tota la documentació, propostes, especificacions i converses amb l'agent/conserge s'han de fer en **català**.

## Imatges i Serveis
- S'utilitzen exclusivament imatges públiques de Docker especificades a la taula de la pràctica (Synapse, Element, matrix-commander, opencode, python, icecast, ffmpeg, nginx).
- No s'utilitza docker build ni es defineix la línia 
ame als fitxers compose.

## Xarxa
- Xarxa Docker dedicada: 172.30.0.0/24.
- Dominis i ports estrictament segons els requisits (ex. colla.lab, ports 8008, 8080, 8000, 8081).

## Flux de treball OpenSpec
- Utilització de changes a openspec/changes/ i arxiu a openspec/changes/archive/ un cop provat i verificat.
- Commits freqüents al llarg de tot el desenvolupament.
