# Proposta: podcast-rss

## Per què cal el change
Cal publicar els canals RSS de podcast (podcast.xml) amb dos episodis d'àudio en MP3 i vídeo (ideos.xml) amb un vídeo MP4 (H.264 i AAC, 1280x720) a través del servei web Nginx, amb suport per a peticions parcials (HTTP range requests) al vídeo.

## Escenaris comprovables
1. http://localhost:8081/podcast.xml retorna un feed RSS vàlid amb els episodis d'àudio.
2. http://localhost:8081/videos.xml retorna un feed RSS vàlid amb el vídeo MP4.
3. El vídeo admet peticions parcials per poder saltar a qualsevol punt des del navegador.
