# 🚂 Railway - Guía Rápida

## Despliegue en 5 minutos

### 1. Crear Proyecto en Railway

1. Ve a [railway.app](https://railway.app) y crea una cuenta
2. Haz clic en **"New Project"**
3. Selecciona **"Deploy from GitHub repo"**
4. Conecta tu repositorio y selecciona `bank_marketing_ML`

### 2. Agregar PostgreSQL

1. En tu proyecto, haz clic en **"+ New"**
2. Selecciona **"Database"** → **"Add PostgreSQL"**
3. ✅ Railway configurará automáticamente `DATABASE_URL`

### 3. Desplegar API

Railway detectará automáticamente:
- ✅ `railway.json` para configuración
- ✅ `docker/Dockerfile` para construir la imagen
- ✅ `run_api.py` como comando de inicio

**No necesitas configurar nada más.**

### 4. Entrenar el Modelo

Una vez desplegado, abre la terminal de Railway y ejecuta:

```bash
python train_model.py
```

O desde tu máquina local con Railway CLI:

```bash
npm i -g @railway/cli
railway login
railway link
railway run python train_model.py
```

### 5. Generar Dominio Público

1. Ve a tu servicio API
2. Settings → **"Generate Domain"**
3. Tu API estará en `https://tu-api.up.railway.app`

### 6. Verificar

```bash
# Health check
curl https://tu-api.up.railway.app/api/v1/health

# Métricas
curl https://tu-api.up.railway.app/api/v1/metrics
```

## ✅ ¡Listo!

Tu API está desplegada y funcionando en Railway.

## 📚 Documentación Completa

Para más detalles, consulta [docs/RAILWAY_DEPLOYMENT.md](docs/RAILWAY_DEPLOYMENT.md)

## 🆘 Problemas Comunes

### "El modelo no está disponible"
→ Entrena el modelo: `railway run python train_model.py`

### "Error de conexión a base de datos"
→ Verifica que el servicio PostgreSQL esté activo en Railway

### "Connection refused" en dashboard
→ Usa el dominio público de Railway, no `localhost`

