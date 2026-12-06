# 🚗 Proyecto Taller 82

**Proyecto Taller 82** es una solución informática completa para talleres mecánicos. Permite realizar diagnósticos a vehículos mediante conexión OBD, registrar revisiones visuales realizadas por el mecánico, almacenar los datos en la nube del taller y generar informes profesionales en PDF listos para ser enviados al cliente por correo electrónico.

---

## 📌 Descripción general

El sistema está dividido en tres componentes principales:

- 🔧 **Cliente OBD (Python + Tkinter)**: Aplicación gráfica que detecta automáticamente dispositivos conectados (USB/Bluetooth), se comunica con el lector ELM327 y permite realizar la lectura del vehículo. El mecánico puede marcar los puntos revisados (motor, chasis, transmisión y sus partes internas).
- 🧠 **API Backend (FastAPI + MySQL)**: Recibe los datos del cliente OBD, los valida y los almacena en una base de datos. También se encarga de generar el informe en PDF y enviarlo por correo al cliente.
- 🌐 **Frontend (Angular)**: Aplicación web donde se puede registrar e iniciar sesión, visualizar los vehículos revisados y generar el informe desde un modal que permite introducir el email del cliente.

---

## ✅ Funcionalidades principales

- Lectura OBD (VIN, RPM, velocidad, códigos de error)
- Registro visual de revisión (motor, chasis, transmisión y detalles como aceite, filtros, etc.)
- Envío automático de datos al backend
- Almacenamiento en base de datos MySQL
- Frontend responsive para gestión de vehículos
- Generación y envío de PDF con logo del vehículo por correo
- Interfaz clara y moderna tanto en cliente como en frontend

---

## 📄 Contenido del informe PDF

- Logotipo de la marca del vehículo
- Fecha y hora de la revisión
- VIN, RPM, velocidad, códigos de error
- Puntos revisados por el mecánico
- Se genera automáticamente tras cada revisión y se envía al email indicado

---

## 🔐 Acceso al sistema

- Registro y login de usuarios desde el frontend
- Panel de vehículos revisados
- Modal de generación de informe con input para el email del cliente

---

## 🛠️ Tecnologías utilizadas

- **Cliente OBD**: Python, Tkinter, ttkbootstrap, PySerial
- **API Backend**: Python, FastAPI, SQLAlchemy, MySQL
- **Frontend**: Angular 18
- **Infraestructura**: Docker, Docker Compose, Traefik, Let's Encrypt
- **Servidor**: Debian 12

---

## 📘 Documentación del Frontend Angular

El frontend de la aplicación está ubicado en la carpeta `taller-front`. Para detalles específicos sobre la instalación, desarrollo y despliegue del frontend, por favor consulta el archivo README que se encuentra en:

```
taller-front/README.md
```

Este documento contiene instrucciones y detalles específicos para trabajar con la aplicación Angular.

---

## 🌐 Demo

- Web: https://taller-front.web82.es/taller-front/ (usuario de prueba `demo` / `demo1234`)
- API (Swagger): https://taller-api.web82.es/taller/api/docs
- Documentación: [API (Sphinx)](https://taller-api.web82.es/taller/api/docs_html/) · [Frontend (Compodoc)](https://taller-front.web82.es/docs_html/)

---

## ⚙️ Puesta en marcha desde cero

Requisitos: Docker con Compose v2 y, para publicarlo, un proxy inverso (aquí Traefik con la red externa `web`).

1. Clona el repositorio:

   ```bash
   git clone https://github.com/Anthonyx82/GestionTallerPFC
   cd GestionTallerPFC
   ```

2. Crea tu `.env` a partir del ejemplo y rellénalo (base de datos, URL pública del frontend y SMTP para enviar los informes). El `.env` **no se sube nunca** a Git.

   ```bash
   cp .env.example .env
   ```

3. Ajusta los dominios de las labels de Traefik en `docker-compose.yml` (`taller-api.…` y `taller-front.…`) y la ruta del volumen de MySQL (`device:`) si no usas `/mnt/raid0/GestionTallerPFC`.

4. Levanta todo:

   ```bash
   docker network create web   # si no existe
   docker compose up -d --build
   ```

5. Comprueba que funciona:
   - API: `https://taller-api.tudominio.com/taller/api/saludo` y Swagger en `/taller/api/docs`.
   - Web: `https://taller-front.tudominio.com/taller-front/` (la raíz redirige ahí).
   - Documentación: API en `/taller/api/docs_html/` y frontend en `/docs_html/`.

6. En el portátil del taller, pon tu API en `API_URL` de `taller-back-api/client.py`, ejecuta el cliente (o genera el `.exe` con PyInstaller), conecta el ELM327 al coche, inicia sesión y lanza la lectura.

### Probar el cliente sin coche

`taller-back-api/tools/fake_elm327.py` crea un puerto serie virtual que responde como un ELM327 (VIN, RPM, velocidad y dos códigos de avería). Con `tools/run_client_fake.py` el cliente lo detecta como si fuera un lector USB real:

```bash
cd taller-back-api
python3 tools/fake_elm327.py &
python3 tools/run_client_fake.py
```

### Despliegue con Portainer

*Stacks → Add stack → Repository*: este repositorio, `refs/heads/main`, *Compose path* `docker-compose.yml` y las variables del `.env` con *Load variables from .env file*. Portainer construye las dos imágenes desde el repositorio.

### Producción

* API y web publicadas con Traefik (`websecure`) y certificados de Let's Encrypt.
* MySQL no se expone: solo lo ve la API dentro de Docker.
* Las dependencias de Python están **fijadas** en `requirements.txt` (una actualización de `passlib`/`bcrypt` sin fijar llegó a romper el login).

---

## 📚 Cómo se generó la documentación

La documentación sale **del propio código**, así que no se queda desactualizada:

- **API (Sphinx):** cada endpoint de `main.py` tiene un *docstring* con parámetros, respuesta y errores. Sphinx (`autodoc`, `napoleon`, `sphinxcontrib-httpdomain`) los convierte en HTML y en un PDF con LaTeX (`taller-back-api/docs`: `make html`, `make latexpdf`). La propia API sirve el HTML en `/taller/api/docs_html/`.
- **Frontend (Compodoc):** lee componentes, servicios y rutas de Angular, con sus comentarios JSDoc, y genera `taller-front/documentation`, que nginx sirve en `/docs_html/`.
- **Capturas automáticas (Puppeteer):** `taller-front/capture-and-inject.ts` inicia sesión en la API con el usuario de demostración, guarda el token en el `localStorage` de un Chrome sin interfaz, recorre todas las pantallas (inicio, registro, login, mis vehículos, edición e informe público) y hace una captura de cada una. `injectJsDocImages()` puede además meter cada captura en el comentario JSDoc de su componente para que aparezca en Compodoc.

  ```bash
  cd taller-front
  npm run docs:build   # capturas → copia de imágenes → compodoc
  ```

---

## 📁 Estructura del proyecto

```
GestionTallerPFC/
├── taller-back-api/          # API FastAPI (main.py), cliente OBD (client.py), tests y docs Sphinx
├── taller-front/             # Angular 18, nginx.conf, docs Compodoc y capture-and-inject.ts
├── docker-compose.yml        # MySQL + API + frontend detrás de Traefik
├── docker-compose.test.yml   # tests de la API en Docker (make test)
├── Memoria.md                # memoria del proyecto
└── .env.example
```

---

## 🤝 Contribuciones

Se aceptan contribuciones en las tres partes del proyecto. Puedes:

* Mejorar el cliente (UI, compatibilidad con más dispositivos OBD)
* Ampliar el backend (nuevos endpoints, autenticación avanzada)
* Mejorar el frontend (diseño, filtros, exportaciones)

Para colaborar:

1. Haz un fork del proyecto.
2. Crea una rama para tu funcionalidad.
3. Abre un Pull Request describiendo los cambios.

---

## ❓ Preguntas frecuentes (FAQ)

**¿Puedo usar este sistema en mi propio taller?**
Sí. Solo necesitas un lector OBD ELM327 y configurar tu servidor o usar Docker.

**¿Puedo modificar el cliente para otro conector OBD?**
Sí, el cliente está en Python y es fácilmente adaptable a otros protocolos o dispositivos.

**¿El cliente funciona en Windows, Linux o ambos?**
Funciona perfectamente en ambos. Recomendado Python 3.10 o superior.

**¿Puedo añadir más puntos de revisión o modificar los existentes?**
Sí, tanto las categorías (motor, chasis, transmisión) como sus elementos internos se pueden modificar fácilmente desde el código del cliente.

---

## 📜 Licencia

Este proyecto se publica bajo licencia **MIT**, lo que te permite usarlo, modificarlo y distribuirlo libremente.

---

## 🎓 Créditos

Desarrollado por [Anthonyx82](https://github.com/Anthonyx82) como **Proyecto Fin de Ciclo de Desarrollo de Aplicaciones Web (DAW)** en el IES Castelar, en 2025.

🔗 Más información y documentación detallada del proyecto disponible en:
[https://www.web82.es/html/programacion/taller/taller.html](https://www.web82.es/html/programacion/taller/taller.html)
