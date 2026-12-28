<img src="https://raw.githubusercontent.com/DIAZGZA/Ha_addon_BOSS_ABS_INSTALL/main/boss_abs_install/logo.png" alt="BOSS ABS Install for Home Assistant" width="480">

# BOSS ABS Install — Bentel Absoluta para Home Assistant

> [!IMPORTANT]
> **Este add-on se ha trasladado al repositorio unificado [DIAZGZA/ha-bentel-absoluta](https://github.com/DIAZGZA/ha-bentel-absoluta)** (junto a la integración Bentel Absoluta y la CRA Receptora), donde además **comparte su sesión ITv2 con la CRA** mediante un *bridge*. Este repositorio queda **archivado**; instala y actualiza desde el repo unificado:
>
> [![Instalar BOSS ABS Install](https://my.home-assistant.io/badges/supervisor_app.svg)](https://my.home-assistant.io/redirect/supervisor_app/?app=0f39764b_boss_abs_install&repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-bentel-absoluta)


Add-on de Home Assistant para acceder a una central **Bentel Absoluta** por IP:
**conectar, leer zonas/particiones y armar/desarmar** en vivo, y **ver la
configuracion de instalador** del panel, desde un panel web. Reutiliza el cliente
**ITv2** del proyecto
[`ha-bentel-absoluta`](https://github.com/DIAZGZA/ha-bentel-absoluta).

[![Añadir repositorio a Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2FHa_addon_BOSS_ABS_INSTALL)

## Como funciona

- **Transporte:** ABS-IP, protocolo **ITv2**, **puerto 3064** (sin cifrado).
  Sesion con codigo de acceso; sondeo periodico de estado.
- **Hace:** estado en vivo de **zonas** (abierta/anulada/alarma/tamper/bateria) y
  **particiones** (armada/lista/alarma/retardos), y **armar/desarmar**.
- **Configuracion de instalador:** pestana que muestra todo el programado del
  panel (zonas, particiones, salidas, usuarios, sistema, comunicaciones...),
  agrupado y con buscador. Se nutre de una **instantanea** exportada de BOSS con
  `tools/boss_export.py` (lee la BD de BOSS en solo lectura) y copiada a
  `/share/boss_config.json`. Los **datos sensibles se enmascaran** por defecto y
  la instantanea **nunca** se sube al repo (`.gitignore`). Ver
  [DOCS](boss_abs_install/DOCS.md).
- **Panel ingress** + API REST (`/api/state`, `/api/arm`, `/api/disarm`,
  `/api/refresh`, `/api/config`).

## Hoja de ruta

- **Lectura/escritura en vivo** de la configuracion por ITv2 (sin depender de la
  instantanea de BOSS). Pendiente: reconstruir el mapa opcion → numero de seccion
  ITv2 (esta en recursos propios del plugin, no en la BD).
- Transporte del DLS cifrado ya identificado por captura real (**TCP 3062**,
  `longitud(2) + AES-ECB(16)`), pero **no es necesario**: el canal **ITv2 (3064)
  va sin cifrar** y expone lectura de secciones.

## Instalacion

1. Añade este repositorio (boton de arriba) o pega la URL en *Ajustes → Add-ons
   → Tienda → ⋮ → Repositorios*.
2. En la central, habilita la **integracion ITv2**: en **BOSS**, menu **IP →
   Interactive Options**, confirma **System Integration Incoming Port = 3064** y
   que la **System Integration Encryption Key** esta en ceros (canal sin cifrar).
   Mas detalle en [DOCS](boss_abs_install/DOCS.md).
3. Instala **BOSS ABS Install**, configura `panel_host`, `panel_port` (3064) y
   `access_code`, y arranca. Abre el panel desde la barra lateral.

## Aviso

Pensado para gestionar tus **propias** centrales. El repositorio no contiene ni
distribuye software, binarios ni claves del fabricante.
