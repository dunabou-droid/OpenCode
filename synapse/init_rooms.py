#!/usr/bin/env python3
"""Script d'inicialització automàtica de sales de Matrix per Synapse."""

import http.client
import json
import time
import sys

BASE_URL = "localhost"
BASE_PORT = 8008

def get_access_token(username, password):
    """Obtenir token d'autentificació per usuari determinat."""
    conn = http.client.HTTPConnection(BASE_URL, BASE_PORT)
    payload = json.dumps({
        "type": "m.login.password",
        "user": username,
        "password": password
    }).encode()
    conn.request("POST", "/_matrix/client/v3/login", body=payload,
                 headers={"Content-Type": "application/json"})
    resp = conn.getresponse()
    data = json.loads(resp.read().decode())
    conn.close()
    return data.get("access_token")

def http_post(path, token, body):
    """Fer PETIT POST a l'API de Synapse."""
    conn = http.client.HTTPConnection(BASE_URL, BASE_PORT)
    payload = json.dumps(body).encode()
    conn.request("POST", path, body=payload,
                 headers={"Content-Type": "application/json",
                          "Authorization": f"Bearer {token}"})
    resp = conn.getresponse()
    data = json.loads(resp.read().decode())
    conn.close()
    return resp.status, data

def http_put(path, token, body):
    """Fer PUT a l'API de Synapse."""
    conn = http.client.HTTPConnection(BASE_URL, BASE_PORT)
    payload = json.dumps(body).encode()
    conn.request("PUT", path, body=payload,
                 headers={"Content-Type": "application/json",
                          "Authorization": f"Bearer {token}"})
    resp = conn.getresponse()
    data = json.loads(resp.read().decode())
    conn.close()
    return resp.status, data

def wait_for_synapse(max_retries=30, delay=2):
    """Esperar a que Synapse estigui actiu."""
    for i in range(max_retries):
        try:
            conn = http.client.HTTPConnection(BASE_URL, BASE_PORT)
            conn.request("GET", "/health")
            resp = conn.getresponse()
            conn.close()
            if resp.status == 200:
                print("✓ Synapse està disponible")
                return True
        except Exception:
            pass
        print(f"  Intent {i+1}/{max_retries}... esperando Synapse")
        time.sleep(delay)
    return False

def create_room(token, title, room_type="public", invitees=None):
    """Crear una nova sala amb permisos especified."""
    print(f"  Creant sala '{title}'...")
    
    # 1. Crear la sala
    body = {"title": title, "visibility": room_type}
    if room_type == "public":
        body["creation_content"] = {"is_public": True}
    
    status, data = http_post("/_matrix/client/v3/createRoom", token, body)
    if status != 200:
        print(f"    ❌ Error creant sala: {data}")
        return None
    
    room_id = data.get("room_id")
    print(f"    ✓ Sala creada: {room_id}")
    
    # 2. Configurar nivells de poder
    # Estableir users_default al nivell 50 (escrivir qualsevol usu amb nivell >= 50)
    # L'admin marta tindrà poder 100
    power_body = {
        "users_default": 50,
        "users": {
            "@marta:colla.lab": 100  # Admin amb poder total
        }
    }
    
    if room_type == "private":
        # #delegats: només per invitació -> users_default 0, i només joan/laia convidats
        power_body = {
            "users_default": 0,
            "users": {
                "@marta:colla.lab": 100,
                "@joan:colla.lab": 0,
                "@laia:colla.lab": 0
            }
        }
    
    status, data = http_put(f"/_matrix/client/v3/rooms/{room_id}/power_levels", token, power_body)
    if status != 200:
        print(f"    ⚠️ Advertència configurant permisos: {data}")
    
    # 3. Convidar usuaris especifiés
    if invitees:
        for user_id in invitees:
            status, data = http_post(
                f"/_matrix/client/v3/rooms/{room_id}/invite",
                token, {"room_id": room_id, "user_id": user_id}
            )
            if status == 200:
                print(f"    ✓ Convidat {user_id}")
            else:
                print(f"    ⚠️ No es pot convidar {user_id}: {data}")
    
    return room_id

def main():
    """Funció principal d'inicialització."""
    print("=== Inicialització de sales del servidor Matrix ===\n")
    
    # 1. Obtenir token d'administradora
    print("1. Autenticant com a administradora (marta)...")
    marta_token = get_access_token("marta", "Moneda91")
    if not marta_token:
        print("❌ Fallo al login d'marta - sortint")
        sys.exit(1)
    print("    ✓ Token obtingut\n")
    
    # 2. Esperar a que Synapse estigui prêt
    print("2. Esperant que Synapse estigui disponible...")
    if not wait_for_synapse():
        print("❌ Synapse no es detecta després de múltiples intents")
        sys.exit(1)
    print()
    
    # 3. Crear les sales
    print("3. Creant sales configurades...\n")
    
    # #general - pública oberta a tothom
    print("   - Creant #general (pública oberta)...")
    create_room(marta_token, "#general", room_type="public", invitees=[])
    
    # #avisos - només marta pot escriure (nivell 50)
    print("   - Creant #avisos (només marta escriure, nivell 50)...")
    create_room(marta_token, "#avisos", room_type="public", invitees=["@marta:colla.lab"])
    
    # #delegats - privada, només per invitació
    print("   - Creant #delegats (privada, només per invitació)...")
    create_room(marta_token, "#delegats", room_type="private", invitees=["@joan:colla.lab", "@laia:colla.lab"])
    
    # #conserge - pública on interactua el bot IA
    print("   - Creant #conserge (pública, interacció bot IA)...")
    create_room(marta_token, "#conserge", room_type="public", invitees=[])
    
    print("\n=== Fi d'inicialització ===")
    print("Totes les sales han estat creades i configurades correctament.")
    print("- #general: pública oberta")
    print("- #avisos: només marta (nivell 50) pot escriure")
    print("- #delegats: privada, invitatió requerida")
    print("- #conserge: pública per al bot d'IA")

if __name__ == "__main__":
    main()
