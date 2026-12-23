# Canary-Ops

**Plataforma de monitorización meteorológica y recomendaciones para viajar en furgoneta por Canarias.**

## Descripción

En Canarias, las condiciones meteorológicas cambian mucho entre islas y zonas, especialmente viento, lluvia y estado del mar.

Canary-Ops ayuda a decidir dónde dormir, trabajar o pasar el día en furgoneta usando datos meteorológicos y marítimos actualizados.

La aplicación recoge datos de APIs REST en formato JSON, los procesa con Python, los guarda en MySQL, aplica reglas de alerta y genera recomendaciones por zonas.

## Arquitectura

Open-Meteo API → Python/FastAPI → MySQL → reglas de alerta → dashboard React → resumen con IA

## Funcionalidades

- Monitorización meteorológica: temperatura, viento, rachas y precipitaciones.
- Previsión marítima: oleaje y condiciones del mar.
- Alertas automáticas: viento fuerte, lluvia u oleaje adverso.
- Recomendaciones por zonas: lugares con mejores condiciones para dormir o trabajar.
- Dashboard interactivo: datos actuales, previsión y alertas.
- Resumen diario con IA: interpretación breve de las condiciones previstas.

## Casos de uso

- ¿Dónde puedo dormir esta noche evitando viento fuerte?
- ¿Qué zonas de costa tienen mejores condiciones hoy?
- ¿Se esperan lluvias, rachas u oleaje en las próximas horas?

## Tecnologías

- Backend: Python + FastAPI
- Frontend: JavaScript / React
- Base de datos: MySQL
- Integración: APIs REST, Open-Meteo
- Formato: JSON
- Automatización: tareas programadas y alertas
- IA: resúmenes meteorológicos
- Cloud: AWS en fase final
- Control de versiones: Git / GitHub

## Fases

0. Repo y README
1. Llamada a Open-Meteo desde Python
2. Modelo MySQL
3. Guardar lecturas meteorológicas
4. Reglas y alertas
5. API propia con FastAPI
6. Dashboard React
7. Resumen con IA
8. Despliegue en AWS

## Próximamente

- Directorio de ubicaciones para dormir y estacionar.
- Información de mareas con fuente específica.
- Más islas, zonas y fuentes de datos.

## Estado del proyecto

En fase inicial. Diseño definido; siguiente paso: llamada a Open-Meteo desde Python y guardado en MySQL.
