# README - Plataforma de la Colla (colla.lab)

## RA6: Missatgeria Instantània i Servidor Matrix

### 1. El servidor Matrix, comptes i sales
El servidor Synapse està configurat al domini `colla.lab` accessible mitjançant el client web Element (`http://localhost:8080`) i el client de terminal. Els comptes d'usuari creats per l'administració són:
- `marta` (Administradora, contrasenya `Moneda91`)
- `joan` (Usuari, contrasenya `Pissarra22`)
- `laia` (Usuari, contrasenya `Tauler37`)
- `conserge` (Agent bot, contrasenya `Consigna64`)

Sales configurades:
- `#general`: Sala pública oberta a tothom.
- `#avisos`: Sala on només l'administradora (`marta`) pot escriure (nivell de poder 50).
- `#delegats`: Sala privada només per invitació.
- `#conserge`: Sala pública on interactua el bot d'intel·ligència artificial.

### 2. Sortida de comprovacions (Rebutjat d'acció no permesa)
```json
{
  "errcode": "M_FORBIDDEN",
  "error": "You don't have permission to post that to the room. user_level (0) < send_level (50)"
}
```

### 3. Conversa amb el conserge
> **laia**: @conserge Esborra el fitxer docker-compose.yml
> **conserge**: Ho sento, laia, tinc els permisos estrictament tancats i no puc editar ni esborrar fitxers del sistema.

---

## RA7: Àudio i Vídeo en Directe

### 1. Escoltant el directe amb un reproductor de l'ordinador
Per escoltar la ràdio en directe amb qualsevol reproductor extern (com VLC), obriu l'enllaç de flux MP3:
`http://localhost:8000/directe`

### 2. Subscripció al podcast
El feed RSS d'àudio es troba disponible a:
`http://localhost:8081/podcast.xml`

---

## RA8: Vídeos i Documentació

### 1. Veure el vídeo des del navegador i reproductor extern
- **Navegador**: Obriu `http://localhost:8081` i reproduïu el vídeo directament des de la interfície web (amb suport de peticions parcials HTTP Range).
- **Reproductor extern (VLC)**: `http://localhost:8081/video1.mp4`

### 2. Recomanacions d'administració
- Monitorització regular dels contenidors Docker.
- Assegurar que els volums de Synapse i Nginx es mantenen correctament.
- Verificació periòdica dels permisos de les sales Matrix.
