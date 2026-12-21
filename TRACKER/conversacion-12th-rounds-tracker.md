# 12th Rounds 2027: plan, método y tracker (conversación)

> Nota: este archivo es una reconstrucción de la conversación a partir del contexto de trabajo. Incluye los mensajes del usuario y las decisiones y entregas principales. No incluye cada salida técnica de las herramientas.

## 1. Plan del libro y del programa

- El usuario quiere escribir el libro/manual **"12th Rounds"** (Twelfth Rounds) sobre 12 negocios digitales, uno por mes durante 2027.
- Cada round dura un mes: quincena A para armar y lanzar (deadline día 15), quincena B para testear (mínimo 15 días) y G3 el día 30 para clasificar el negocio.
- Los negocios exitosos entran en un ciclo de mejora continua. Los que no funcionan se documentan en el libro como parte del aprendizaje.
- Meta: libertad financiera, geográfica y de tiempo.
- Rounds 1 a 3 (enero a marzo de 2027): negocios digitales de presupuesto cero o muy bajo, usando suscripciones de herramientas de IA que ya tiene.
- Importación de primer producto prevista para marzo de 2027, con capital de aproximadamente USD 7000 (bono anual de fines de febrero).

## 2. Lista de 25 ideas y filtro a 12

- Primer paso: lista de 25 negocios digitales y de comercio, filtrada a 12 con un banco de reserva de 13.
- Idea 6 (newsletter paga) reemplazada por **clipping y edición de videos**.
- Idea 25 redefinida como **curso de importación multipaís con método mixto** (1688, Made-in-China.com y Alibaba), para LATAM y no solo Argentina y Uruguay. Se diferencia del curso de Joaquín Méndez "Woker", que se apoya en Alibaba.
- El usuario pidió una columna de **mes propuesto** en cada listado.
- Cada país de LATAM es una idea separada, una por round, no un frente paralelo.
- Compra de cursos de terceros (Sol Ortiz, Adriana Felisolas) solo después de que un round previo genere ingresos, con verificación de trayectoria antes de pagar.
- Triangulación USA–Panamá: el usuario no entiende todavía su ventaja. Queda pendiente verificarla con un despachante de aduana o un abogado.
- Venezuela: el usuario cree que puede ser buen lugar para invertir con un eventual cambio de gobierno. Se aclaró que es una apuesta política y que el plan debe funcionar con las reglas vigentes.

## 3. Ponderación de puntajes

- El usuario preguntó de dónde salía la ponderación y si era una alucinación.
- Respuesta: los nueve pesos (margen 15, velocidad 15, autosostenibilidad 15, inversión 10, escalabilidad 10, afinidad 10, demanda 10, riesgo 10, aprendizaje 5) y las notas por idea son una **propuesta del asistente, no validada ni acordada**. No son datos de mercado.
- Se aclaró que la ponderación 40/20/20/20 de la sección 8 es otra cosa: evalúa rounds ya ejecutados, no el ranking de 25.
- Se generó el desglose completo por idea (ver `archivos-del-plan/resumen_12th_rounds_2027_v5.md`, sección 15.1).

## 4. Tope por grupo

- Propuesta del asistente: máximo cuatro ideas por grupo (servicios, digitales, audiencia, físicos).
- Con el clipping en diciembre, los servicios quedan en cinco. Queda pendiente decidir si el tope sube a cinco o se cambia una idea de servicios.

## 5. Documentos generados

- Resumen del plan en versiones 2, 3, 4 y 5 (Markdown, HTML y PDF). La versión 5 corrige la referencia errónea a la sección 8 y agrega el desglose por criterio.
- Mapa mental en MindMeister: https://www.mindmeister.com/app/map/4134359006 (revisión 4, con el puntaje propuesto y la nota sobre la ponderación final).
- Memoria personal del asistente actualizada con las decisiones y comentarios del usuario.

## 6. Tracker de seguimiento (pedido del 17/12)

El usuario pidió un sistema con:
- Dashboard general y por round, con matriz FODA.
- Notificaciones de pendientes, alarmas de desvío de ruta, evaluación de riesgos, hitos cumplidos y alarmas por incumplimiento de plazos.
- Actualización en tiempo real por negocio, con ventas, devoluciones y contabilidad administrativa.
- Indicadores en tiempo real: capital utilizado, TIR, ROE, ROAS y EBITDA.
- App para Android y para Windows.
- Garantía de 7 días por negocio.

Decisiones tomadas con el usuario:
- **Plataforma:** PWA única, instalable en Android y Windows.
- **Tiempo real:** Supabase (el usuario debe crear su proyecto y pasar la URL y la clave pública; nunca la contraseña en el chat).
- **Garantía de 7 días:** reembolso al cliente. Las devoluciones dentro de ese plazo restan del ingreso neto.

Entregado en la carpeta `codigo-tracker/`:
- `index.html`: versión 1 con dashboard, rounds, ventas y devoluciones, gastos, alertas, FODA y gráfico de caja. Los datos se guardan en localStorage.
- `schema.sql`: tablas para Supabase con tiempo real.
- `manifest.json` y `sw.js`: instalación como app.
- `CLAUDE.md`: contexto para continuar en Claude Code.
- `README.md`.

Pendiente del tracker:
1. Conectar Supabase y sincronizar en tiempo real.
2. Notificaciones de pendientes e hitos vencidos.
3. Matriz de riesgos por round.
4. Contabilidad completa (libro diario y balance).
5. Empaquetado para Android (Trusted Web Activity o Capacitor), si se quiere publicar en Google Play.

## 7. Cómo seguir

- El usuario decidió seguir el trabajo en **Claude Code** desde su PC, usando la carpeta TRACKER del repositorio y el archivo `CLAUDE.md`.
- Como trabaja desde una tablet, se guardó todo en el repositorio de GitHub `Samendez10/Apps-de-CLAUDE`, dentro de la carpeta TRACKER.

## 8. Privacidad

- El repositorio es público. La conversación original incluye datos personales y de familiares (salud, situación económica y del plan). El usuario fue advertido y eligió guardar la conversación completa.
