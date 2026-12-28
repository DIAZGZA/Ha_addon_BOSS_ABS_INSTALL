# BOSS ABS Install — Bentel Absoluta para Home Assistant

Add-on de Home Assistant para acceder a una central **Bentel Absoluta** por IP.
Primera version (rebanada minima): **conectar, leer zonas/particiones y
armar/desarmar** desde un panel web, reutilizando el cliente **ITv2** del
proyecto [`ha-bentel-absoluta`](https://github.com/DIAZGZA/ha-bentel-absoluta).

[![Añadir repositorio a Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2FHa_addon_BOSS_ABS_INSTALL)

## Como funciona

- **Transporte:** ABS-IP, protocolo **ITv2**, **puerto 3064** (sin cifrado).
  Sesion con codigo de acceso; sondeo periodico de estado.
- **Hace:** estado en vivo de **zonas** (abierta/anulada/alarma/tamper/bateria) y
  **particiones** (armada/lista/alarma/retardos), y **armar/desarmar**.
- **Panel ingress** + API REST (`/api/state`, `/api/arm`, `/api/disarm`,
  `/api/refresh`).

## Hoja de ruta

- **Fase 2 — configuracion de instalador** (secciones del BOSS/DLS). El
  transporte del DLS ya esta identificado por captura real: **TCP 3062**, trama
  `longitud(2) + AES-ECB(16 bytes)`, con un handshake inicial en claro. Queda
  derivar la clave AES para leer/escribir la programacion.

## Instalacion

1. Añade este repositorio (boton de arriba) o pega la URL en *Ajustes → Add-ons
   → Tienda → ⋮ → Repositorios*.
2. Instala **BOSS ABS Install**, configura `panel_host`, `panel_port` (3064) y
   `access_code`, y arranca. Abre el panel desde la barra lateral.

## Aviso

Pensado para gestionar tus **propias** centrales. El repositorio no contiene ni
distribuye software, binarios ni claves del fabricante.
