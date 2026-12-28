# BOSS ABS Install

Acceso a una central **Bentel Absoluta** por IP (ABS-IP, protocolo **ITv2**,
puerto **3064**): lectura de **zonas** y **particiones**, y **armado/desarmado**,
desde un panel web. La configuracion de instalador (secciones del BOSS/DLS)
llegara en versiones posteriores.

## Requisitos en la central

- El modulo **ABS-IP** debe tener habilitada la **integracion ITv2** y ser
  accesible por IP desde Home Assistant (puerto 3064 por defecto).
- Un **codigo de acceso** valido para iniciar sesion.

## Configuracion

| Opcion | Descripcion |
|---|---|
| `panel_host` | IP de la central (modulo ABS-IP). |
| `panel_port` | Puerto ITv2 (por defecto `3064`). |
| `access_code` | Codigo de acceso para la sesion. |
| `poll_seconds` | Cada cuanto se sondea el estado (1–60 s). |
| `arming_enabled` | Permitir armar/desarmar desde el panel. |
| `log_level` | Nivel de log. |

## Creditos

El cliente ITv2 reutiliza el trabajo del proyecto
[`ha-bentel-absoluta`](https://github.com/DIAZGZA/ha-bentel-absoluta) (DIAZGZA).

> Pensado para gestionar tus **propias** centrales. El repositorio no contiene
> ni distribuye software ni binarios del fabricante.
