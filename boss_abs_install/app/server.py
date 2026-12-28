#!/usr/bin/env python3
"""BOSS ABS Install - add-on de Home Assistant.

Acceso a una central Bentel Absoluta por IP (ABS-IP, protocolo ITv2, puerto
3064) con vistas de instalador. Esta primera rebanada reutiliza el cliente ITv2
de ha-bentel-absoluta para: conectar, leer estado de zonas y particiones, y
armar/desarmar. La configuracion de instalador (secciones) se añadira despues.
"""
import asyncio
import logging
import os
import sys

from aiohttp import web

sys.path.insert(0, os.path.dirname(__file__))
from itv2.client import AbsolutaClient, ITv2Error  # noqa: E402
from itv2.const import ArmMode  # noqa: E402

LOG = logging.getLogger("boss_abs_install")

CONF = {
    "panel_host": os.environ.get("PANEL_HOST", "").strip(),
    "panel_port": int(os.environ.get("PANEL_PORT", "3064") or 3064),
    "access_code": os.environ.get("ACCESS_CODE", ""),
    "poll_seconds": float(os.environ.get("POLL_SECONDS", "5") or 5),
    "arming_enabled": os.environ.get("ARMING_ENABLED", "true").lower() == "true",
    "log_level": os.environ.get("LOG_LEVEL", "info"),
}

ARM_MODES = {
    "away": ArmMode.AWAY,
    "stay": ArmMode.STAY,
    "night": ArmMode.INSTANT_STAY,
    "force_away": ArmMode.FORCE_AWAY,
    "force_stay": ArmMode.FORCE_STAY,
}


def _setup_logging():
    lvl = {
        "trace": logging.DEBUG, "debug": logging.DEBUG, "info": logging.INFO,
        "notice": logging.INFO, "warning": logging.WARNING,
        "error": logging.ERROR, "fatal": logging.CRITICAL,
    }.get(CONF["log_level"], logging.INFO)
    logging.basicConfig(level=lvl, format="%(asctime)s %(levelname)s %(name)s: %(message)s")


def build_state(c: AbsolutaClient) -> dict:
    parts = {}
    for pid, ps in sorted(c.partitions.items()):
        parts[pid] = {
            "id": pid,
            "label": c.partition_labels.get(pid) or f"Particion {pid}",
            "armed": ps.armed,
            "stay": ps.stay,
            "away": ps.away,
            "ready": ps.ready,
            "alarm": ps.alarm,
            "entry_delay": ps.entry_delay,
            "exit_delay": ps.exit_delay,
            "troubles": ps.troubles,
        }
    zones = {}
    for zid, zs in sorted(c.zones.items()):
        zones[zid] = {
            "id": zid,
            "label": c.zone_labels.get(zid) or f"Zona {zid}",
            "open": zs.open,
            "alarm": zs.alarm,
            "tamper": zs.tamper,
            "fault": zs.fault,
            "low_battery": zs.low_battery,
            "bypassed": zs.bypassed,
        }
    info = c.info
    return {
        "connected": c.connected,
        "stage": c.stage,
        "host": c.host,
        "port": c.port,
        "arming_enabled": CONF["arming_enabled"],
        "panel": {
            "firmware": getattr(info, "firmware", None),
            "product_id": getattr(info, "product_id", None),
            "identifier": getattr(info, "identifier", None),
            "max_zones": getattr(info, "max_zones", None),
            "max_partitions": getattr(info, "max_partitions", None),
        },
        "system_label": c.system_label,
        "partitions": parts,
        "zones": zones,
    }


async def api_state(request):
    return web.json_response(build_state(request.app["client"]))


async def api_arm(request):
    if not CONF["arming_enabled"]:
        return web.json_response({"error": "arming disabled"}, status=403)
    data = await request.json()
    part = int(data.get("partition", 0))
    mode = ARM_MODES.get(str(data.get("mode", "away")).lower(), ArmMode.AWAY)
    try:
        await request.app["client"].arm(part, mode)
        return web.json_response({"ok": True})
    except ITv2Error as e:
        return web.json_response({"error": str(e)}, status=400)


async def api_disarm(request):
    if not CONF["arming_enabled"]:
        return web.json_response({"error": "arming disabled"}, status=403)
    data = await request.json()
    part = int(data.get("partition", 0))
    try:
        await request.app["client"].disarm(part)
        return web.json_response({"ok": True})
    except ITv2Error as e:
        return web.json_response({"error": str(e)}, status=400)


async def api_refresh(request):
    request.app["client"].request_refresh()
    return web.json_response({"ok": True})


async def panel_page(request):
    return web.Response(text=PANEL_HTML, content_type="text/html")


async def on_start(app):
    c = AbsolutaClient(
        CONF["panel_host"],
        CONF["access_code"],
        port=CONF["panel_port"],
        poll_interval=CONF["poll_seconds"],
    )
    app["client"] = c
    if not CONF["panel_host"]:
        LOG.warning("panel_host vacio: configura la IP de la central Absoluta (ABS-IP).")
        return
    await c.start()
    LOG.info("Cliente ITv2 iniciado -> %s:%s", CONF["panel_host"], CONF["panel_port"])


async def on_cleanup(app):
    c = app.get("client")
    if c:
        await c.stop()


def main():
    _setup_logging()
    app = web.Application()
    app.router.add_get("/", panel_page)
    app.router.add_get("/api/state", api_state)
    app.router.add_post("/api/arm", api_arm)
    app.router.add_post("/api/disarm", api_disarm)
    app.router.add_post("/api/refresh", api_refresh)
    app.on_startup.append(on_start)
    app.on_cleanup.append(on_cleanup)
    web.run_app(app, host="0.0.0.0", port=8099)


PANEL_HTML = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BOSS ABS Install</title>
<style>
 body{font-family:system-ui,sans-serif;margin:0;background:#0f1115;color:#e6e6e6}
 header{padding:14px 20px;background:#151924;border-bottom:1px solid #222;display:flex;justify-content:space-between;align-items:center}
 h1{font-size:17px;margin:0} .sub{font-size:12px;color:#9aa}
 .wrap{padding:16px;max-width:1000px;margin:0 auto}
 .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
 .card{background:#151924;border:1px solid #222;border-radius:12px;padding:12px}
 .tag{display:inline-block;font-size:11px;padding:2px 7px;border-radius:999px;margin:2px 3px 0 0}
 .on{background:#3ad17a22;color:#3ad17a;border:1px solid #3ad17a55}
 .off{background:#2a2f3a;color:#9aa}
 .al{background:#ff6b6b22;color:#ff6b6b;border:1px solid #ff6b6b55}
 .ok{color:#3ad17a}.bad{color:#ff6b6b}
 button{background:#2b6cff;color:#fff;border:0;border-radius:8px;padding:6px 10px;margin:3px 3px 0 0;cursor:pointer;font-size:12px}
 button.d{background:#444b5a} button:disabled{opacity:.4;cursor:not-allowed}
 h2{font-size:13px;color:#9aa;margin:18px 0 8px;text-transform:uppercase;letter-spacing:.04em}
</style></head>
<body>
<header>
 <div><h1>BOSS ABS Install</h1><div class="sub" id="sub">conectando…</div></div>
 <button class="d" onclick="refresh()">Actualizar</button>
</header>
<div class="wrap">
 <h2>Particiones</h2><div class="grid" id="parts"></div>
 <h2>Zonas</h2><div class="grid" id="zones"></div>
</div>
<script>
let ARM=true;
function t(txt,cls){return '<span class="tag '+cls+'">'+txt+'</span>';}
async function post(u,b){await fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})});setTimeout(tick,400);}
function refresh(){post('api/refresh');}
function arm(p,m){post('api/arm',{partition:p,mode:m});}
function disarm(p){post('api/disarm',{partition:p});}
async function tick(){
 let s; try{ s=await (await fetch('api/state')).json(); }catch(e){return;}
 ARM=s.arming_enabled;
 const pz=s.panel||{};
 document.getElementById('sub').innerHTML =
   (s.connected?'<span class=ok>CONECTADO</span>':'<span class=bad>desconectado ('+s.stage+')</span>')
   + ' · ' + s.host + ':' + s.port
   + (pz.firmware?(' · fw '+pz.firmware):'') + (s.system_label?(' · '+s.system_label):'');
 const P=document.getElementById('parts'); P.innerHTML='';
 for(const k in s.partitions){const p=s.partitions[k];
   let tags=''; tags+=p.armed?t(p.stay?'ARMADO STAY':(p.away?'ARMADO AWAY':'ARMADO'),'on'):t('desarmado','off');
   if(p.ready)tags+=t('lista','on'); if(p.alarm)tags+=t('ALARMA','al');
   if(p.entry_delay)tags+=t('entrada','al'); if(p.exit_delay)tags+=t('salida','al');
   if(p.troubles)tags+=t('avería','al');
   let btns = ARM ? ('<div>'
     + '<button onclick="arm('+p.id+',\\'away\\')">Armar AWAY</button>'
     + '<button onclick="arm('+p.id+',\\'stay\\')">Armar STAY</button>'
     + '<button class=d onclick="disarm('+p.id+')">Desarmar</button></div>') : '';
   P.innerHTML += '<div class="card"><b>'+p.label+'</b><div>'+tags+'</div>'+btns+'</div>';
 }
 const Z=document.getElementById('zones'); Z.innerHTML='';
 for(const k in s.zones){const z=s.zones[k];
   let tags=z.open?t('ABIERTA','al'):t('cerrada','on');
   if(z.bypassed)tags+=t('anulada','off'); if(z.alarm)tags+=t('ALARMA','al');
   if(z.tamper)tags+=t('tamper','al'); if(z.fault)tags+=t('fallo','al');
   if(z.low_battery)tags+=t('batería','al');
   Z.innerHTML += '<div class="card"><b>'+z.id+'. '+z.label+'</b><div>'+tags+'</div></div>';
 }
}
setInterval(tick,2000); tick();
</script>
</body></html>"""


if __name__ == "__main__":
    main()
