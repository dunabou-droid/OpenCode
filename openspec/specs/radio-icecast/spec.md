# Especificació: radio-icecast

## Requisits
- Servei 
adio: libretime/icecast:2.5.0, IP 172.30.0.40, port 8000:8000. Contrasenya font: Emissio58, admin: Antena73.
- Servei missora: linuxserver/ffmpeg:9.0.2, IP 172.30.0.41. Converteix missora-musica.wav a MP3 cap a /directe.
- Servei web: 
ginx:1.27-alpine, IP 172.30.0.50, port 8081:80. Reprodueix el directe.
