#!/usr/bin/env python3
# =============================================================================
#  AUTODIAGNÓSTICO — Algoritmos y Programación — FAMAF · UNC
#  servidor.py  —  Backend Flask · desplegado en Render
# =============================================================================

# ╔══════════════════════════════════════════════════════════════════════════╗
# ║                         GUÍA A — PREPARAR GITHUB                        ║
# ╠══════════════════════════════════════════════════════════════════════════╣
# ║                                                                          ║
# ║  PASO 1 — Crear cuenta en GitHub (si no tenés una)                       ║
# ║  ─────────────────────────────────────────────────                       ║
# ║  1. Andá a https://github.com y hacé clic en "Sign up".                  ║
# ║  2. Completá el formulario con email, contraseña y nombre de usuario.    ║
# ║  3. Verificá tu cuenta desde el email que te llega.                      ║
# ║                                                                          ║
# ║  PASO 2 — Crear el repositorio PRIVADO (preguntas + resultados)          ║
# ║  ────────────────────────────────────────────────────────────────        ║
# ║  1. Hacé clic en "+" (esquina superior derecha) → "New repository".      ║
# ║  2. Nombre sugerido: ayp-datos                                           ║
# ║  3. Marcá "Private".                                                     ║
# ║  4. Hacé clic en "Create repository".                                    ║
# ║  5. En la página del repo, hacé clic en "uploading an existing file"     ║
# ║     y subí preguntas.json.                                               ║
# ║  6. Mensaje de commit: "Agrego preguntas.json" → "Commit changes".       ║
# ║  Nota: resultados.csv lo crea el servidor automáticamente en el primer   ║
# ║  intento completado. No necesitás subirlo vos.                           ║
# ║                                                                          ║
# ║  PASO 3 — Crear el repositorio PÚBLICO (código del servidor)             ║
# ║  ─────────────────────────────────────────────────────────────           ║
# ║  1. Igual que el paso 2, pero con otro nombre: ayp-servidor              ║
# ║  2. Marcá "Public".                                                      ║
# ║  3. Subí servidor.py y requirements.txt a ese repo.                      ║
# ║                                                                          ║
# ║  PASO 4 — Crear un Personal Access Token (classic)                       ║
# ║  ─────────────────────────────────────────────────                       ║
# ║  1. Andá a https://github.com/settings/tokens                            ║
# ║  2. Clic en "Generate new token" → "Generate new token (classic)".       ║
# ║  3. "Note": autodiagnostico-ayp                                          ║
# ║  4. "Expiration": "No expiration" (o la fecha que prefieras).            ║
# ║  5. "Select scopes": marcá solo "repo" (el primer casillero).            ║
# ║     Eso habilita lectura y escritura en repos privados.                  ║
# ║  6. Hacé clic en "Generate token" al final de la página.                 ║
# ║  7. COPIÁ el token ahora (empieza con "ghp_"). GitHub lo muestra         ║
# ║     solo una vez. Guardalo en un lugar seguro. NUNCA lo subas a GitHub.  ║
# ║                                                                          ║
# ╚══════════════════════════════════════════════════════════════════════════╝

# ╔══════════════════════════════════════════════════════════════════════════╗
# ║                       GUÍA B — DESPLEGAR EN RENDER                       ║
# ╠══════════════════════════════════════════════════════════════════════════╣
# ║                                                                          ║
# ║  PASO 1 — Crear cuenta en Render                                         ║
# ║  ─────────────────────────────                                           ║
# ║  1. Andá a https://render.com → "Get Started for Free".                  ║
# ║  2. Elegí "Continue with GitHub" y autorizá la conexión.                 ║
# ║                                                                          ║
# ║  PASO 2 — Crear un Web Service                                           ║
# ║  ─────────────────────────────                                           ║
# ║  1. En el dashboard: "New +" → "Web Service".                            ║
# ║  2. Elegí "Build and deploy from a Git repository".                      ║
# ║  3. Seleccioná el repo PÚBLICO "ayp-servidor".                           ║
# ║  4. Completá los campos:                                                 ║
# ║                                                                          ║
# ║     Name:          autodiagnostico-ayp   (o el nombre que prefieras)     ║
# ║     Region:        Oregon (US West)                                      ║
# ║     Branch:        main                                                  ║
# ║     Runtime:       Python 3                                              ║
# ║     Build Command: pip install -r requirements.txt                       ║
# ║     Start Command: python servidor.py                                    ║
# ║     Instance Type: Free                                                  ║
# ║                                                                          ║
# ║  PASO 3 — Configurar variables de entorno                                ║
# ║  ─────────────────────────────────────────                               ║
# ║  En "Environment Variables" agregá estas (una por una):                  ║
# ║                                                                          ║
# ║     Variable            Valor                                            ║
# ║     ──────────────      ──────────────────────────────────────────       ║
# ║     GITHUB_TOKEN        ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx                 ║
# ║                         (el token generado en la Guía A)                ║
# ║     GITHUB_REPO         tu_usuario/ayp-datos                            ║
# ║                         (usuario GitHub / nombre del repo privado)      ║
# ║     GITHUB_BRANCH       main                                            ║
# ║     PREGUNTAS_PATH      preguntas.json                                  ║
# ║     RESULTADOS_PATH     resultados.csv                                  ║
# ║     DOMINIO_EMAIL       mi.unc.edu.ar                                   ║
# ║     MAX_INTENTOS        3                                               ║
# ║     PREGUNTAS_POR_TEMA  3                                               ║
# ║     ADMIN_TOKEN         una_contrasena_larga_y_secreta                  ║
# ║                                                                          ║
# ║  PASO 4 — Desplegar y verificar                                          ║
# ║  ─────────────────────────────                                           ║
# ║  1. Hacé clic en "Create Web Service".                                   ║
# ║  2. Esperá 2-5 minutos. Seguí el proceso en la pestaña "Logs".           ║
# ║  3. El servidor está listo cuando veas en los logs:                      ║
# ║       Running on http://0.0.0.0:10000                                    ║
# ║       Preguntas cargadas: N                                              ║
# ║  4. Si hay errores rojos, revisá que todas las variables de entorno      ║
# ║     estén bien escritas (sin espacios extra, sin comillas).              ║
# ║                                                                          ║
# ║  PASO 5 — Obtener la URL final                                           ║
# ║  ────────────────────────────                                            ║
# ║  La URL aparece en la parte superior del dashboard de tu servicio,       ║
# ║  con la forma: https://autodiagnostico-ayp.onrender.com                  ║
# ║  Copiá esa URL y enviásela al asistente para generar cliente.py.         ║
# ║                                                                          ║
# ║  NOTA — Plan gratuito de Render:                                         ║
# ║  El servidor se "duerme" tras 15 min sin peticiones. La primera          ║
# ║  petición del día puede tardar ~30 seg. El cliente muestra un aviso.     ║
# ║                                                                          ║
# ╚══════════════════════════════════════════════════════════════════════════╝

import os
import json
import sqlite3
import base64
import time
import random
import csv
import io
from datetime import datetime
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from urllib.parse import quote

from flask import Flask, request, jsonify

# ══════════════════════════════════════════════════════════════════════════
#  CONFIGURACIÓN DESDE VARIABLES DE ENTORNO
# ══════════════════════════════════════════════════════════════════════════

GITHUB_TOKEN       = os.environ.get("GITHUB_TOKEN", "")
GITHUB_REPO        = os.environ.get("GITHUB_REPO", "")
GITHUB_BRANCH      = os.environ.get("GITHUB_BRANCH", "main")
PREGUNTAS_PATH     = os.environ.get("PREGUNTAS_PATH", "preguntas.json")
RESULTADOS_PATH    = os.environ.get("RESULTADOS_PATH", "resultados.csv")
DOMINIO_EMAIL      = os.environ.get("DOMINIO_EMAIL", "mi.unc.edu.ar")
MAX_INTENTOS       = int(os.environ.get("MAX_INTENTOS", "3"))
PREGUNTAS_POR_TEMA = int(os.environ.get("PREGUNTAS_POR_TEMA", "3"))
ADMIN_TOKEN        = os.environ.get("ADMIN_TOKEN", "")
PORT               = int(os.environ.get("PORT", "10000"))

# Nombres legibles de temas (clave interna -> etiqueta para el CSV y logs)
NOMBRE_TEMA = {
    "terminal"      : "Terminal y sistema de archivos",
    "tipos"         : "Variables y tipos",
    "operadores"    : "Operadores",
    "condicionales" : "Condicionales",
    "ciclos_for"    : "Ciclos for",
    "ciclos_while"  : "Ciclos while",
    "funciones"     : "Funciones",
    "return"        : "Uso de return",
    "scope"         : "Scope y closures",
    "lectura_codigo": "Lectura de código",
    "cadenas"       : "Cadenas",
    "listas"        : "Listas y tuplas",
    "pep8"          : "PEP 8",
}

# ══════════════════════════════════════════════════════════════════════════
#  APLICACIÓN FLASK
# ══════════════════════════════════════════════════════════════════════════

app = Flask(__name__)

# Cache en memoria: lista de preguntas normalizadas
_banco_preguntas: list = []


# ══════════════════════════════════════════════════════════════════════════
#  GITHUB API — FUNCIONES AUXILIARES
# ══════════════════════════════════════════════════════════════════════════

def _github_headers() -> dict:
    return {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept"       : "application/vnd.github.v3+json",
        "Content-Type" : "application/json",
    }


def _github_get(path: str) -> dict:
    """GET a la API de GitHub. Devuelve el JSON decodificado."""
    url = (
        f"https://api.github.com/repos/{GITHUB_REPO}"
        f"/contents/{quote(path)}?ref={GITHUB_BRANCH}"
    )
    req = Request(url, headers=_github_headers())
    with urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def _github_put(path: str, content_bytes: bytes, message: str, sha: str = None) -> dict:
    """Crea o actualiza un archivo en GitHub. Devuelve la respuesta JSON."""
    url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{quote(path)}"
    payload = {
        "message" : message,
        "branch"  : GITHUB_BRANCH,
        "content" : base64.b64encode(content_bytes).decode(),
    }
    if sha:
        payload["sha"] = sha
    data = json.dumps(payload).encode()
    req  = Request(url, data=data, headers=_github_headers(), method="PUT")
    with urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


# ══════════════════════════════════════════════════════════════════════════
#  CARGA Y NORMALIZACIÓN DE PREGUNTAS
# ══════════════════════════════════════════════════════════════════════════

def _normalizar(pregunta: dict, indice: int) -> dict:
    """
    Añade campos internos a cada pregunta:
      _temas  : lista normalizada de temas
      _indice : posición en el banco original

    Regla de normalización (nunca modifica el JSON original):
        _temas = pregunta.get("temas") or [pregunta.get("tema")]

    A partir de aquí, todo el código del servidor trabaja con _temas.
    Nunca se accede directamente a "tema" ni a "temas" en el resto del código.
    """
    p = dict(pregunta)
    p["_temas"]  = pregunta.get("temas") or [pregunta.get("tema")]
    p["_indice"] = indice
    return p


def cargar_banco() -> None:
    """Descarga preguntas.json desde GitHub, normaliza y cachea en memoria."""
    global _banco_preguntas
    resp             = _github_get(PREGUNTAS_PATH)
    raw              = base64.b64decode(resp["content"]).decode("utf-8")
    preguntas_raw    = json.loads(raw)
    _banco_preguntas = [_normalizar(p, i) for i, p in enumerate(preguntas_raw)]
    print(f"Preguntas cargadas: {len(_banco_preguntas)}", flush=True)


# ══════════════════════════════════════════════════════════════════════════
#  BASE DE DATOS SQLITE — ESTADO POR EMAIL
# ══════════════════════════════════════════════════════════════════════════

DB_PATH = "estado.db"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS intentos (
                id             INTEGER PRIMARY KEY AUTOINCREMENT,
                email          TEXT    NOT NULL,
                intento_numero INTEGER NOT NULL,
                indices_usados TEXT    NOT NULL,
                timestamp      TEXT    NOT NULL
            )
        """)
        con.commit()


def _intentos_email(email: str) -> list:
    """Devuelve filas (intento_numero, indices_usados, timestamp) para el email."""
    with sqlite3.connect(DB_PATH) as con:
        cur = con.execute(
            "SELECT intento_numero, indices_usados, timestamp "
            "FROM intentos WHERE email = ? ORDER BY intento_numero",
            (email,)
        )
        return cur.fetchall()


def _indices_usados_email(email: str) -> set:
    """Conjunto de índices ya usados por este email en todos sus intentos."""
    usados = set()
    for _, idx_json, _ in _intentos_email(email):
        usados.update(json.loads(idx_json))
    return usados


def _registrar_intento(email: str, numero: int, indices: list) -> None:
    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            "INSERT INTO intentos (email, intento_numero, indices_usados, timestamp) "
            "VALUES (?, ?, ?, ?)",
            (email, numero, json.dumps(indices), datetime.utcnow().isoformat())
        )
        con.commit()


def _reiniciar_email(email: str) -> None:
    with sqlite3.connect(DB_PATH) as con:
        con.execute("DELETE FROM intentos WHERE email = ?", (email,))
        con.commit()


# ══════════════════════════════════════════════════════════════════════════
#  SELECCIÓN DE PREGUNTAS CON DEDUPLICACIÓN POR ÍNDICE
# ══════════════════════════════════════════════════════════════════════════

def seleccionar_preguntas(email: str) -> tuple:
    """
    Selecciona PREGUNTAS_POR_TEMA preguntas por tema de las no usadas por este email.

    Una pregunta con dos temas aparece como candidata en ambos grupos.
    La deduplicación por índice garantiza que no aparezca dos veces
    en el mismo intento aunque haya sido elegida en dos grupos distintos.

    Devuelve (lista_de_preguntas_normalizadas, lista_de_indices).
    """
    ya_usados = _indices_usados_email(email)

    # Construir grupos por tema excluyendo preguntas ya usadas
    por_tema: dict = {t: [] for t in NOMBRE_TEMA}
    for p in _banco_preguntas:
        if p["_indice"] in ya_usados:
            continue
        for tema in p["_temas"]:
            if tema in por_tema:
                por_tema[tema].append(p)

    seleccion   = []
    indices_sel = set()   # deduplicación

    for tema in NOMBRE_TEMA:
        # Excluir preguntas ya elegidas en este intento (por otro tema)
        candidatos = [p for p in por_tema[tema] if p["_indice"] not in indices_sel]
        n          = min(PREGUNTAS_POR_TEMA, len(candidatos))
        elegidos   = random.sample(candidatos, n)
        for p in elegidos:
            seleccion.append(p)
            indices_sel.add(p["_indice"])

    return seleccion, list(indices_sel)


# ══════════════════════════════════════════════════════════════════════════
#  CÁLCULO DEL DIAGNÓSTICO
# ══════════════════════════════════════════════════════════════════════════

def calcular_diagnostico(preguntas: list, respuestas: list) -> dict:
    """
    Calcula diagnóstico por tema y habilidad.

    Una respuesta contribuye a TODOS los temas de la pregunta:
        for tema in temas_normalizados:
            resultado[tema]["total"] += 1
            if es_correcta:
                resultado[tema]["correctas"] += 1

    El porcentaje por tema puede calcularse sobre distinta cantidad de
    preguntas según el tema, lo cual es correcto y esperado.
    """
    resultado = {t: {"total": 0, "correctas": 0, "habilidades": {}} for t in NOMBRE_TEMA}

    for preg, resp_idx in zip(preguntas, respuestas):
        temas_norm  = preg.get("_temas") or preg.get("temas") or [preg.get("tema")]
        es_correcta = (resp_idx == preg["correcta"])
        hab         = preg.get("habilidad", "otro")

        for tema in temas_norm:
            if tema not in resultado:
                resultado[tema] = {"total": 0, "correctas": 0, "habilidades": {}}
            resultado[tema]["total"] += 1
            if es_correcta:
                resultado[tema]["correctas"] += 1
            habs = resultado[tema]["habilidades"]
            if hab not in habs:
                habs[hab] = {"total": 0, "correctas": 0}
            habs[hab]["total"] += 1
            if es_correcta:
                habs[hab]["correctas"] += 1

    # Calcular porcentajes
    for tema, datos in resultado.items():
        t = datos["total"]
        datos["pct"] = round(datos["correctas"] / t * 100, 1) if t > 0 else 0.0
        for hab, hd in datos["habilidades"].items():
            ht = hd["total"]
            hd["pct"] = round(hd["correctas"] / ht * 100, 1) if ht > 0 else 0.0

    return resultado


# ══════════════════════════════════════════════════════════════════════════
#  GUARDADO EN GITHUB — resultados.csv
# ══════════════════════════════════════════════════════════════════════════

COLUMNAS_CSV = (
    ["timestamp", "email", "intento", "puntaje_total_pct"]
    + list(NOMBRE_TEMA.keys())
)


def _leer_csv_github() -> tuple:
    """
    Lee resultados.csv desde GitHub.
    Devuelve (filas: list[list], sha: str|None).
    Si el archivo no existe, devuelve ([], None).
    """
    try:
        resp   = _github_get(RESULTADOS_PATH)
        sha    = resp["sha"]
        raw    = base64.b64decode(resp["content"]).decode("utf-8")
        reader = csv.reader(io.StringIO(raw))
        filas  = list(reader)
        return filas, sha
    except HTTPError as e:
        if e.code == 404:
            return [], None
        raise


def guardar_resultado_github(
    email: str, intento: int, pct_total: float, diagnostico: dict
) -> None:
    """
    Lee el CSV actual, agrega una fila y lo vuelve a subir.
    Reintenta hasta 3 veces si hay conflicto de SHA (commit concurrente).
    """
    nueva_fila = (
        [
            datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
            email,
            str(intento),
            f"{pct_total:.1f}",
        ]
        + [
            f"{diagnostico.get(t, {}).get('pct', 0.0):.1f}"
            for t in NOMBRE_TEMA.keys()
        ]
    )

    for intento_commit in range(3):
        filas, sha = _leer_csv_github()
        if not filas:
            filas = [COLUMNAS_CSV]
        filas.append(nueva_fila)

        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows(filas)
        contenido = buf.getvalue().encode("utf-8")

        try:
            _github_put(
                RESULTADOS_PATH,
                contenido,
                f"Resultado: {email} — intento {intento}",
                sha=sha,
            )
            return  # éxito
        except HTTPError as e:
            if e.code == 409 and intento_commit < 2:
                # Conflicto: otro commit llegó primero; reintentar con SHA nuevo
                time.sleep(0.5)
                continue
            raise


# ══════════════════════════════════════════════════════════════════════════
#  UTILIDADES
# ══════════════════════════════════════════════════════════════════════════

def _pregunta_para_cliente(p: dict) -> dict:
    """Devuelve solo los campos que necesita el cliente."""
    return {
        "indice"   : p["_indice"],
        "temas"    : p["_temas"],      # lista normalizada
        "tipo"     : p.get("tipo", ""),
        "habilidad": p.get("habilidad", ""),
        "enunciado": p["enunciado"],
        "codigo"   : p.get("codigo"),
        "opciones" : p["opciones"],
        "correcta" : p["correcta"],
    }


def _validar_email(email: str) -> bool:
    email = email.strip().lower()
    sufijo = "@" + DOMINIO_EMAIL
    return (
        email.endswith(sufijo)
        and len(email) > len(sufijo)
        and " " not in email
    )


# ══════════════════════════════════════════════════════════════════════════
#  ENDPOINTS
# ══════════════════════════════════════════════════════════════════════════

@app.route("/iniciar", methods=["POST"])
def iniciar():
    """
    Recibe:  { "email": "alumno@mi.unc.edu.ar" }
    Devuelve:
    {
        "email":            "...",
        "intento":          N,
        "max_intentos":     M,
        "restantes":        R,
        "total_preguntas":  K,
        "preguntas":        [ {...}, ... ]
    }
    """
    data  = request.get_json(force=True, silent=True) or {}
    email = data.get("email", "").strip().lower()

    if not _validar_email(email):
        return jsonify({
            "error": f"El email debe tener el formato alumno@{DOMINIO_EMAIL}."
        }), 400

    filas      = _intentos_email(email)
    n_intentos = len(filas)

    if n_intentos >= MAX_INTENTOS:
        return jsonify({
            "error"              : f"Alcanzaste el límite de {MAX_INTENTOS} intentos.",
            "intentos_realizados": n_intentos,
        }), 403

    preguntas, indices = seleccionar_preguntas(email)

    if not preguntas:
        return jsonify({
            "error": "No hay suficientes preguntas disponibles para este intento."
        }), 409

    numero_intento = n_intentos + 1
    _registrar_intento(email, numero_intento, indices)

    return jsonify({
        "email"          : email,
        "intento"        : numero_intento,
        "max_intentos"   : MAX_INTENTOS,
        "restantes"      : MAX_INTENTOS - numero_intento,
        "total_preguntas": len(preguntas),
        "preguntas"      : [_pregunta_para_cliente(p) for p in preguntas],
    })


@app.route("/resultados", methods=["POST"])
def resultados():
    """
    Recibe:
    {
        "email":      "alumno@mi.unc.edu.ar",
        "intento":    N,
        "preguntas":  [ {...}, ... ],
        "respuestas": [0, 2, 1, ...]
    }
    Devuelve el diagnóstico completo.
    """
    data       = request.get_json(force=True, silent=True) or {}
    email      = data.get("email", "").strip().lower()
    intento    = data.get("intento", 0)
    preguntas  = data.get("preguntas", [])
    respuestas = data.get("respuestas", [])

    if not _validar_email(email):
        return jsonify({"error": "Email inválido."}), 400

    if len(preguntas) != len(respuestas):
        return jsonify({
            "error": "La cantidad de preguntas y respuestas no coincide."
        }), 400

    # Re-normalizar _temas en las preguntas recibidas del cliente
    for p in preguntas:
        if "_temas" not in p:
            p["_temas"] = p.get("temas") or [p.get("tema")]

    total_c     = sum(1 for p, r in zip(preguntas, respuestas) if r == p["correcta"])
    total       = len(preguntas)
    pct_total   = round(total_c / total * 100, 1) if total > 0 else 0.0
    diagnostico = calcular_diagnostico(preguntas, respuestas)

    # Guardar en GitHub (no bloquea la respuesta si falla)
    try:
        guardar_resultado_github(email, intento, pct_total, diagnostico)
    except Exception as exc:
        print(f"[WARN] No se pudo guardar CSV en GitHub: {exc}", flush=True)

    return jsonify({
        "email"          : email,
        "intento"        : intento,
        "max_intentos"   : MAX_INTENTOS,
        "total_correctas": total_c,
        "total_preguntas": total,
        "pct_total"      : pct_total,
        "diagnostico"    : diagnostico,
    })


@app.route("/estado/<path:email>", methods=["GET"])
def estado(email):
    """
    Uso del docente: historial de intentos de un alumno.
    GET /estado/alumno@mi.unc.edu.ar
    """
    email = email.strip().lower()
    filas = _intentos_email(email)
    return jsonify({
        "email"             : email,
        "total_intentos"    : len(filas),
        "intentos_restantes": max(0, MAX_INTENTOS - len(filas)),
        "intentos": [
            {
                "numero"   : f[0],
                "indices"  : json.loads(f[1]),
                "timestamp": f[2],
            }
            for f in filas
        ],
    })


@app.route("/reiniciar/<path:email>", methods=["POST"])
def reiniciar(email):
    """
    Reinicia los intentos de un email.
    Requiere header:  Authorization: Bearer <ADMIN_TOKEN>
    """
    auth = request.headers.get("Authorization", "")
    if not ADMIN_TOKEN or auth != f"Bearer {ADMIN_TOKEN}":
        return jsonify({"error": "No autorizado."}), 401

    email = email.strip().lower()
    _reiniciar_email(email)
    return jsonify({
        "ok"     : True,
        "email"  : email,
        "mensaje": "Intentos reiniciados correctamente.",
    })


@app.route("/ping", methods=["GET"])
def ping():
    """Health check."""
    return jsonify({"ok": True, "preguntas_cargadas": len(_banco_preguntas)})


# ══════════════════════════════════════════════════════════════════════════
#  ARRANQUE
# ══════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if not GITHUB_TOKEN:
        print("[ERROR] Falta la variable de entorno GITHUB_TOKEN.", flush=True)
    if not GITHUB_REPO:
        print("[ERROR] Falta la variable de entorno GITHUB_REPO.", flush=True)

    init_db()
    cargar_banco()

    app.run(host="0.0.0.0", port=PORT, debug=False)
