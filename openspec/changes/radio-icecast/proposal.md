# Proposta: radio-icecast

## Per què cal el change
Cal implementar el servei de ràdio en directe amb Icecast (libretime/icecast:2.5.0 al port 8000:8000, IP 172.30.0.40) alimentat pel servei emissora (linuxserver/ffmpeg:9.0.2, IP 172.30.0.41) convertint el fitxer WAV a MP3 al punt de muntatge /directe, i reproduint-ho al servei web Nginx (
ginx:1.27-alpine, port 8081:80, IP 172.30.0.50).

## Escenaris comprovables
1. Icecast emet al punt de muntatge /directe en format MP3.
2. L'administració de la ràdio rebutja contrasenyes incorrectes.
3. La pàgina inicial del servei web (http://localhost:8081) reprodueix el directe correctament al navegador.
