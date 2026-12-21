# Contexto del proyecto: 12th Rounds 2027

Simón (Buenos Aires) escribe el libro "12th Rounds": 12 negocios digitales, uno por mes en 2027. Cada round dura un mes: quincena A para armar y lanzar (deadline día 15, G1 día 2 y G2 día 15), quincena B para testear (mínimo 15 días), G3 el día 30 para clasificar el negocio. Los negocios exitosos entran en un ciclo de mejora continua.

## Qué hay en esta carpeta
- index.html: tracker v1 (PWA). Dashboard, rounds, ventas y devoluciones, gastos, alertas, FODA. Datos en localStorage.
- schema.sql: tablas para Supabase (tiempo real). Pendiente de conectar.
- manifest.json, sw.js: instalación como app en Android y Windows.
- score.py: ranking de 25 ideas con nueve criterios. Pesos y notas son propuesta sin validar.
- resumen_12th_rounds_2027_v5.pdf: resumen del plan (versión 5).

## Decisiones tomadas
- Plataforma: PWA única (Android y Windows). Tiempo real con Supabase.
- Garantía de 7 días por negocio = reembolso al cliente. Las devoluciones dentro de 7 días restan del ingreso neto.
- Indicadores: capital usado, TIR, ROE, ROAS y EBITDA, en tiempo real por negocio.

## Pendientes (en orden sugerido)
1. Conectar Supabase: crear proyecto, ejecutar schema.sql, reemplazar localStorage por el cliente de Supabase con suscripciones en tiempo real. La clave pública va en un archivo de configuración; nunca la clave secreta en el front.
2. Notificaciones de pendientes e hitos vencidos (Notification API o notificaciones de Supabase).
3. Matriz de riesgos por round (probabilidad × impacto).
4. Contabilidad: libro diario y balance simple, además del flujo de caja.
5. Empaquetado Android (Trusted Web Activity o Capacitor) si se quiere publicar en Google Play.

## Reglas de trabajo
- Todo el texto de la interfaz y de los documentos va en español rioplatense neutro.
- No guardar credenciales en el repositorio. Usar variables de entorno o un archivo local ignorado por git.
- Antes de cambiar fórmulas de métricas, explicar el cambio: son decisiones financieras del usuario.
