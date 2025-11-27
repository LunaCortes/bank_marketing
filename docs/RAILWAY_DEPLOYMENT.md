# 🚂 Guía de Despliegue en Railway

Esta guía te ayudará a desplegar el proyecto Bank Marketing ML en Railway.

## 📋 Requisitos Previos

1. Cuenta en [Railway](https://railway.app)
2. Repositorio Git (GitHub, GitLab, o Bitbucket)
3. Proyecto clonado y listo para desplegar

## 🚀 Pasos para Desplegar

### 1. Preparar el Repositorio

Asegúrate de que tu código esté en un repositorio Git y que esté sincronizado:

```bash
git add .
git commit -m "Preparar para despliegue en Railway"
git push origin main
```

### 2. Crear Proyecto en Railway

1. Ve a [Railway Dashboard](https://railway.app/dashboard)
2. Haz clic en **"New Project"**
3. Selecciona **"Deploy from GitHub repo"** (o tu proveedor Git)
4. Conecta tu repositorio y selecciona el proyecto `bank_marketing_ML`

### 3. Agregar Servicio PostgreSQL

1. En tu proyecto de Railway, haz clic en **"+ New"**
2. Selecciona **"Database"** → **"Add PostgreSQL"**
3. Railway creará automáticamente un servicio PostgreSQL
4. **Importante**: Railway proporcionará automáticamente la variable `DATABASE_URL`

### 4. Desplegar el Servicio API

1. En tu proyecto de Railway, haz clic en **"+ New"** → **"GitHub Repo"**
2. Selecciona el mismo repositorio
3. Railway detectará automáticamente el `railway.json` y usará el Dockerfile configurado
4. El servicio se llamará automáticamente según el nombre del repositorio

**Configuración del servicio API:**

- **Build Command**: Se ejecuta automáticamente desde el Dockerfile
- **Start Command**: `python run_api.py` (definido en railway.json)
- **Port**: Railway asignará automáticamente el puerto (usará la variable `$PORT`)

### 5. Configurar Variables de Entorno

En el servicio API, ve a la pestaña **"Variables"** y configura:

#### Variables Automáticas (Railway las proporciona):
- `DATABASE_URL` - ✅ Se configura automáticamente cuando agregas PostgreSQL
- `PORT` - ✅ Se configura automáticamente por Railway
- `RAILWAY_PUBLIC_DOMAIN` - ✅ Se configura automáticamente si generas un dominio público

#### Variables Opcionales (si necesitas valores específicos):
```env
# Solo si necesitas sobrescribir valores por defecto
DB_NAME=bank_marketing
DB_USER=postgres
API_HOST=0.0.0.0
```

**Nota**: Railway proporciona `DATABASE_URL` automáticamente, que ya está configurado para usar `asyncpg` en el código.

### 6. Entrenar el Modelo

Una vez que el servicio API esté desplegado, necesitas entrenar el modelo:

#### Opción A: Desde Railway CLI

```bash
# Instalar Railway CLI
npm i -g @railway/cli

# Login
railway login

# Conectar al proyecto
railway link

# Ejecutar comando de entrenamiento
railway run python train_model.py
```

#### Opción B: Desde la Terminal de Railway

1. Ve a tu servicio API en Railway
2. Haz clic en la pestaña **"Deployments"**
3. Haz clic en el deployment más reciente
4. Abre la **"Terminal"**
5. Ejecuta: `python train_model.py`

#### Opción C: Agregar como Script de Inicio (Temporal)

Puedes modificar temporalmente el `run_api.py` para entrenar el modelo si no existe:

```python
# Agregar al inicio de run_api.py (temporal)
from pathlib import Path
if not (Path("models/decision_tree_model.pkl").exists()):
    import subprocess
    subprocess.run(["python", "train_model.py"])
```

### 7. Generar Dominio Público (Opcional)

1. En tu servicio API, ve a la pestaña **"Settings"**
2. Haz clic en **"Generate Domain"**
3. Railway generará un dominio público (ej: `tu-api.up.railway.app`)
4. Este dominio se usará automáticamente en `RAILWAY_PUBLIC_DOMAIN`

### 8. Desplegar Dashboard (Opcional)

Si quieres desplegar el dashboard como un servicio separado:

1. En Railway, haz clic en **"+ New"** → **"GitHub Repo"**
2. Selecciona el mismo repositorio
3. En la configuración del servicio:
   - **Service Name**: `dashboard` (o el nombre que prefieras)
   - **Dockerfile Path**: `docker/Dockerfile.dashboard`
   - **Start Command**: `python run_dashboard.py`

4. Configurar variables de entorno del Dashboard:
   ```env
   # URL de la API (usar el dominio público de Railway)
   API_URL=https://tu-api.up.railway.app
   
   # O usar variables de Railway
   RAILWAY_PUBLIC_DOMAIN=tu-api.up.railway.app
   
   # Base de datos (mismo DATABASE_URL que el servicio API)
   DATABASE_URL=<copiar desde el servicio API>
   ```

5. Generar dominio público para el dashboard

## 🔧 Configuración de Variables de Entorno

### Servicio API

| Variable | Valor | Descripción |
|----------|-------|-------------|
| `DATABASE_URL` | Auto | Proporcionada automáticamente por Railway PostgreSQL |
| `PORT` | Auto | Asignado automáticamente por Railway |
| `RAILWAY_PUBLIC_DOMAIN` | Auto | Si generas dominio público |
| `API_HOST` | `0.0.0.0` | Host para escuchar (opcional) |

### Servicio Dashboard (si lo despliegas)

| Variable | Valor | Descripción |
|----------|-------|-------------|
| `API_URL` | `https://tu-api.up.railway.app` | URL completa de la API |
| `DATABASE_URL` | Auto | Mismo que el servicio API |
| `PORT` | Auto | Asignado automáticamente por Railway |
| `DASHBOARD_HOST` | `0.0.0.0` | Host para escuchar (opcional) |

## 📊 Verificar el Despliegue

### 1. Verificar API

```bash
# Health check
curl https://tu-api.up.railway.app/api/v1/health

# Debería responder:
# {"status":"healthy","timestamp":"..."}
```

### 2. Verificar Modelo

```bash
# Obtener métricas (esto también entrenará el modelo si no existe)
curl https://tu-api.up.railway.app/api/v1/metrics
```

### 3. Hacer una Predicción

```bash
curl -X POST https://tu-api.up.railway.app/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 59,
    "job": "admin.",
    "marital": "married",
    "education": "secondary",
    "default": "no",
    "balance": 2343.0,
    "housing": "yes",
    "loan": "no",
    "contact": "unknown",
    "day": 5,
    "month": "may",
    "duration": 1042,
    "campaign": 1,
    "pdays": -1,
    "previous": 0,
    "poutcome": "unknown"
  }'
```

## 🐛 Troubleshooting

### Error: "El modelo no está disponible"

**Solución**: Necesitas entrenar el modelo. Sigue el paso 6 de esta guía.

### Error: "Error al inicializar base de datos"

**Causas posibles**:
1. El servicio PostgreSQL no está activo
2. `DATABASE_URL` no está configurada correctamente

**Solución**:
1. Verifica que el servicio PostgreSQL esté corriendo en Railway
2. Verifica que `DATABASE_URL` esté configurada en las variables de entorno
3. Revisa los logs del servicio API en Railway

### Error: "Connection refused" en el Dashboard

**Causa**: El dashboard no puede conectarse a la API.

**Solución**:
1. Verifica que `API_URL` esté configurada correctamente en el servicio Dashboard
2. Usa el dominio público de Railway (no `localhost` o `api:8000`)
3. Asegúrate de que el servicio API tenga un dominio público generado

### El modelo se pierde después de cada deploy

**Causa**: Los archivos en `models/` no persisten entre deployments.

**Soluciones**:
1. **Usar Railway Volumes** (Recomendado):
   - En Railway, ve a tu servicio API
   - Agrega un **Volume** montado en `/app/models`
   - Los modelos persistirán entre deployments

2. **Entrenar en cada deploy** (Alternativa):
   - Agrega un script de inicio que verifique si el modelo existe
   - Si no existe, entrena automáticamente

3. **Usar almacenamiento externo** (Avanzado):
   - Subir modelos a S3, Google Cloud Storage, etc.
   - Descargar al iniciar el servicio

## 📝 Notas Importantes

1. **Persistencia de Datos**: Railway proporciona volúmenes persistentes. Considera montar un volumen para `models/` si no quieres reentrenar en cada deploy.

2. **Límites de Railway**:
   - Plan gratuito tiene límites de uso
   - Los servicios se suspenden después de inactividad
   - Considera el plan Pro para producción

3. **Base de Datos**: Railway PostgreSQL es un servicio gestionado. Los datos persisten automáticamente.

4. **Logs**: Puedes ver los logs en tiempo real en la pestaña **"Deployments"** de cada servicio.

5. **Variables de Entorno**: Railway permite compartir variables entre servicios. Usa **"Shared Variables"** en la configuración del proyecto.

## 🔗 Enlaces Útiles

- [Railway Documentation](https://docs.railway.app)
- [Railway CLI](https://docs.railway.app/develop/cli)
- [Railway Pricing](https://railway.app/pricing)

## ✅ Checklist de Despliegue

- [ ] Repositorio Git configurado y sincronizado
- [ ] Proyecto creado en Railway
- [ ] Servicio PostgreSQL agregado
- [ ] Servicio API desplegado
- [ ] Variables de entorno configuradas
- [ ] Modelo entrenado
- [ ] Dominio público generado (opcional)
- [ ] API verificada con health check
- [ ] Predicción de prueba exitosa
- [ ] Dashboard desplegado (opcional)
- [ ] Volúmenes persistentes configurados (opcional)

---

**¡Tu proyecto debería estar funcionando en Railway!** 🎉

Si encuentras algún problema, revisa los logs en Railway y consulta la sección de Troubleshooting.

