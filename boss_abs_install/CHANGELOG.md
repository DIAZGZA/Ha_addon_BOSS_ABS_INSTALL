# Changelog

## 0.1.0
- Primera version funcional (rebanada minima). Reutiliza el cliente **ITv2** de
  `ha-bentel-absoluta` para hablar con la central Bentel Absoluta por **ABS-IP
  (puerto 3064)**:
  - Conexion y sesion ITv2 con codigo de acceso.
  - Lectura en vivo de **zonas** y **particiones** (estado, etiquetas).
  - **Armar / desarmar** particiones desde el panel ingress.
- Panel web (ingress) + API REST (`/api/state`, `/api/arm`, `/api/disarm`,
  `/api/refresh`).

### Pendiente (fase 2)
- Configuracion de instalador (lectura/escritura de secciones del BOSS/DLS).
  Transporte identificado: **TCP 3062**, trama `longitud(2) + AES-ECB(16)`;
  handshake inicial en claro con token del panel. Falta derivar la clave AES.
