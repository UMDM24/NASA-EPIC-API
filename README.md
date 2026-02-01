# NASA EPIC API - Visor de la Tierra en Estado Natural

## Descripción General

### ¿Qué hace la API?
Esta aplicación consume la **API EPIC (Earth Polychromatic Imaging Camera)** de la NASA para obtener metadatos e imágenes diarias de la Tierra tomadas desde el satélite **DSCOVR**, ubicado en el punto de Lagrange L1. La aplicación actúa como un intermediario asíncrono que simplifica la búsqueda de imágenes terrestres y datos astronómicos.

### ¿Qué información devuelve?
- **Imágenes de la Tierra**: Enlaces directos a archivos en formato PNG.
- **Estado Natural**: Filtrado exclusivo de la colección `natural` (color real).
- **Metadatos Geográficos**: Coordenadas de latitud y longitud del centro de la imagen (centroid).
- **Posición Espacial**: Coordenadas J2000 del satélite, el Sol y la Luna respecto a la Tierra.

### ¿Para qué sirve?
- Visualizar la rotación terrestre y eventos astronómicos como tránsitos lunares.
- Obtener datos técnicos sobre la posición de la Tierra en el espacio en fechas específicas.
- Automatizar la descarga de imágenes del "punto azul pálido" en su estado más puro.

---

## Endpoints de la NASA Utilizados

La aplicación interactúa con los siguientes recursos de la NASA:

### 1. Metadata API (Consulta de Información)
Utilizado para obtener el listado de imágenes y sus parámetros técnicos.

| Campo | Descripción |
|-------|-------------|
| **URL Base** | `https://epic.gsfc.nasa.gov/api` |
| **Colección** | `natural` |
| **Método HTTP** | `GET` |

### 2. Archive API (Acceso a Archivos)
Utilizado para generar los enlaces directos a las imágenes PNG.
`https://epic.gsfc.nasa.gov/archive/natural/{año}/{mes}/{día}/png/{nombre_archivo}.png`

---

## Endpoints de Nuestra Aplicación (FastAPI)

### 1. Última Semana (Estado Natural)
Muestra las imágenes disponibles desde la fecha actual hasta 7 días atrás.

| Campo | Descripción |
|-------|-------------|
| **URL** | `http://localhost:8000/api/v1/last-week` |
| **Método HTTP** | `GET` |

### 2. Búsqueda por Intervalo de Fechas
Permite filtrar fotos entre dos fechas específicas (Máximo 31 días).

| Parámetro | Tipo | Requerido | Descripción |
|-----------|------|-----------|-------------|
| `start_date` | date | ✅ Sí | Fecha inicio (YYYY-MM-DD) |
| `end_date` | date | ✅ Sí | Fecha fin (YYYY-MM-DD) |

**Ejemplo:** `http://localhost:8000/api/v1/range?start_date=2024-12-01&end_date=2024-12-07`

---

## Manejo de Errores

| Código HTTP | Significado | Causa Común |
|-------------|-------------|-------------|
| `400` | Bad Request | Fecha inicio > fecha fin o rango demasiado amplio. |
| `502` | Bad Gateway | El servidor de la NASA no responde. |
| `503` | Service Unavailable | Error de conexión con el servicio externo. |

---

## Configuración Requerida

### Variables de Entorno (.env)
```env
NASA_API_BASE_URL=[https://epic.gsfc.nasa.gov/api](https://epic.gsfc.nasa.gov/api)
NASA_ARCHIVE_URL=[https://epic.gsfc.nasa.gov/archive](https://epic.gsfc.nasa.gov/archive)

Tecnologías Utilizadas
Python 3.12+
FastAPI: Framework principal.
HTTPX: Cliente asíncrono para consumo de API.
Pydantic: Validación de esquemas y configuraciones.

🚀 Instalación y Ejecución
Activar Entorno Virtual:

```bash
venv\Scripts\activate
```
Instalar Dependencias:
```bash
pip install -r requirements.txt
```
Lanzar API:
```bash
uvicorn main:app --reload
```

👤 Autor
Nombre: Uberto De aguas

Proyecto: Taller 1 - Diplomado .NET

Fecha: Enero 2026
