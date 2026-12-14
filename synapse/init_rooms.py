#!/usr/bin/env python3
import http.client
import json
import time
import sys
from urllib.parse import quote

BASE_HOST = "xat"
BASE_PORT = 8008
DOMAIN = "colla.lab"


def api_request(method, path, token=None, body=None):
    conn = http.client.HTTPConnection(BASE_HOST, BASE_PORT, timeout=15)

    headers = {"Content-Type": "application/json"}

    if token:
        headers["Authorization"] = f"Bearer {token}"

    body_bytes = json.dumps(body).encode("utf-8") if body is not None else None

    try:
        conn.request(method, path, body=body_bytes, headers=headers)
        resp = conn.getresponse()
        raw = resp.read()
        data = json.loads(raw.decode("utf-8")) if raw else {}
        return resp.status, data
    finally:
        conn.close()


def login(username, password):
    status, data = api_request(
        "POST",
        "/_matrix/client/v3/login",
        body={
            "type": "m.login.password",
            "user": username,
            "password": password
        }
    )

    if status == 200:
        return data.get("access_token")

    print("Error de login:", data)
    return None


def create_room(token, name, visibility, invitees=None):
    invitees = invitees or []

    body = {
        "name": name,
        "visibility": visibility,
        "preset": "public_chat" if visibility == "public" else "private_chat",
        "invite": invitees
    }

    if visibility == "public":
        body["room_alias_name"] = name.lstrip("#")

    status, data = api_request(
        "POST",
        "/_matrix/client/v3/createRoom",
        token,
        body
    )

    if status != 200:
        print(f"Error creant {name}:", data)
        return False

    room_id = data["room_id"]

    if name == "#avisos":
        power_body = {
            "users_default": 0,
            "events_default": 50,
            "state_default": 50,
            "events": {
                "m.room.message": 50
            }
        }

        path = (
            f"/_matrix/client/v3/rooms/"
            f"{quote(room_id, safe='')}/state/m.room.power_levels/"
        )

        status, result = api_request(
            "PUT",
            path,
            token,
            power_body
        )

        if status != 200:
            print("Error configurant #avisos:", result)
            return False

    print(f"   {name} creada correctament: {room_id}")
    return True


def main():
    print("=== CONFIGURACIÓ DEL SERVIDOR MATRIX ===")

    print("\n1. Esperant Synapse...")

    disponible = False

    for intent in range(60):
        try:
            status, data = api_request(
                "GET",
                "/_matrix/client/versions"
            )

            if status == 200:
                disponible = True
                print("Synapse està disponible.")
                break

        except Exception as e:
            print(f"Intent {intent + 1}/60: {e}")

        time.sleep(2)

    if not disponible:
        print("Synapse no està disponible.")
        sys.exit(1)

    print("\n2. Login de Marta...")

    token = login("marta", "Moneda91")

    if not token:
        sys.exit(1)

    print("Login correcte.")

    print("\n3. Creant la sala que falta...")

    # Només creem avisos perquè les altres tres ja existeixen.
    sales = [
        ("#avisos", "public", [])
    ]

    correctes = 0

    for name, visibility, invitees in sales:
        if create_room(token, name, visibility, invitees):
            correctes += 1

    print("\n=== RESULTAT FINAL ===")
    print(f"Sales creades: {correctes}/1")

    if correctes == 1:
        print("La sala #avisos s'ha creat correctament.")
    else:
        print("Hi ha hagut errors. Revisa els missatges anteriors.")


if __name__ == "__main__":
    main()
