# Proposta: comptes-i-sales

## Per què cal el change
Cal configurar els comptes d'usuaris (marta com a administradora, joan, laia i conserge) i les sales del servidor Matrix (#general, #avisos, #delegats i #conserge), establint els permisos i nivells de poder corresponents (nivell 50 a #avisos, invitació requerida a #delegats, etc.) i verificant que el client de terminal pot enviar missatges a #general.

## Escenaris comprovables
1. marta, joan i laia inicien sessió correctament.
2. joan (nivell 0) intenta escriure a #avisos i el servidor respon M_FORBIDDEN.
3. laia intenta entrar a #delegats sense invitació i el servidor respon M_FORBIDDEN.
4. Un missatge enviat des del servei terminal apareix a #general.
