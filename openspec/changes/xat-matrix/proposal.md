# Proposta: xat-matrix

## Per què cal el change
Cal desplegar el servidor de missatgeria Matrix (Synapse) juntament amb el client web (Element) i un client de terminal per constituir el nucli de comunicació de la plataforma colla.lab. Això permet a la colla disposar d'un sistema de missatgeria federat i de codi obert on els comptes són gestionats per l'administració.

## Escenaris comprovables
1. El servei Synapse arrenca correctament al port 8008 i domini colla.lab.
2. El client Element arrenca al port 8080 i es connecta automàticament a Synapse mostrant el domini colla.lab.
3. El registre obert d'usuaris està desactivat (els usuaris no es poden crear un compte ells mateixos).
