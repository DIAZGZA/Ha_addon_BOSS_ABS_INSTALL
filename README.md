# Bentel Absoluta para Home Assistant

Add-on para integrar y **programar** desde Home Assistant las centrales antiintrusión Bentel **Absoluta Plus** (ABS18, ABS48, ABS128 y ABS630).

A través de la conexión con los módulos **ABS-IP**, **ABS-LTE** o **ABS-GSM**, permite gestionar todos los parámetros de la central de forma sencilla y segura, directamente desde Home Assistant: programación completa de la configuración, control de armado y desarmado, estado de particiones y zonas, y exposición de las entidades para paneles y automatizaciones.

> Este proyecto replica, sobre Home Assistant, funciones de la app oficial de instaladores **ABS Install** de Bentel Security. No está afiliado ni respaldado por Bentel Security / Johnson Controls.

---

## Hardware compatible

| Central | Estado |
|---|---|
| ABS18 | ✅ |
| ABS48 | ✅ |
| ABS128 | ✅ |
| ABS630 | ✅ |

**Módulos de conexión:** ABS-IP, ABS-LTE, ABS-GSM.

---

## Características

- 🔧 Programación completa de la configuración de la central
- 🛡️ Armado y desarmado total y por particiones
- 📊 Estado en tiempo real de particiones y zonas
- 🔔 Eventos de alarma, sabotaje y averías
- 🏠 Entidades nativas de Home Assistant (`alarm_control_panel`, `binary_sensor`, `sensor`) para paneles y automatizaciones

---

## Instalación

1. En Home Assistant, ve a **Ajustes → Complementos → Tienda de complementos**.
2. Menú ⋮ (arriba a la derecha) → **Repositorios**.
3. Añade la URL de este repositorio:
   ```
   https://github.com/DIAZGZA/Ha_addon_BOSS_ABS_INSTALL
   ```
4. Busca **Bentel Absoluta** en la lista y pulsa **Instalar**.
5. Arranca el add-on y, opcionalmente, activa **Iniciar al arrancar** y **Watchdog**.

---

## Configuración

Ejemplo de opciones del add-on:

```yaml
host: 192.168.1.50        # IP del módulo ABS-IP / ABS-LTE / ABS-GSM
port: 10001               # Puerto de conexión
pin: "000000"             # Código de instalador / usuario
scan_interval: 10         # Segundos entre consultas de estado
log_level: info           # trace | debug | info | warning | error
```

| Opción | Tipo | Descripción |
|---|---|---|
| `host` | string | Dirección IP del módulo de comunicación |
| `port` | int | Puerto TCP de la central |
| `pin` | string | Código de acceso para programación/control |
| `scan_interval` | int | Intervalo de sondeo del estado (segundos) |
| `log_level` | string | Nivel de detalle de los registros |

> ⚠️ El `pin` concede acceso a la central. Guárdalo con cuidado y no lo publiques en el repositorio ni en capturas.

---

## Uso

Una vez configurado, el add-on expone las entidades en Home Assistant:

- `alarm_control_panel.absoluta` — armado/desarmado y estado general
- `binary_sensor.zona_*` — estado de cada zona
- `sensor.particion_*` — estado de cada partición

Puedes usarlas en tarjetas Lovelace y en automatizaciones como cualquier otra entidad.

---

## Aviso

Este software interactúa con un sistema de seguridad. Úsalo bajo tu responsabilidad y verifica siempre el comportamiento del sistema con pruebas controladas. Una mala configuración puede dejar la central en un estado no deseado.

---

## Créditos

Desarrollado por [DIAZGZA](https://github.com/DIAZGZA).

Protocolo basado en el análisis de la app oficial **ABS Install** (Bentel Security).
