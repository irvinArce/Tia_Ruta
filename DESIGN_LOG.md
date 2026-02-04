# 📒 Design Log: TiaRuta
**Proyecto:** Mapa Interactivo para Exploración Urbana y Senderismo en Tijuana.
**Autor:** Arce Llamas Irvin de Jesus
**Tecnologías:** Flask, Leaflet.js, Tailwind CSS.

---

## 🟢 Actividad 1: La Primera Impresión (Landing Page)
**Objetivo:** Comunicar la propuesta de valor y captar la atención del usuario.

* **Decisión de Diseño:** Se implementó una "Hero Section" con un fondo topográfico estilizado para evocar aventura.
* **Concepto UX:** *Heurística #2 de Nielsen (Correspondencia entre el sistema y el mundo real).* Usamos un lenguaje familiar para el explorador y un CTA (Call to Action) claro: "Explorar Mapa".
* **Justificación:** El diseño visual inspira seguridad y aventura, diferenciándose de un mapa genérico.



---

## 🔵 Actividad 2: El Lienzo del Mapa (Layout)
**Objetivo:** Configurar el área de trabajo principal priorizando la ergonomía.

* **Decisión de Diseño:** El mapa ocupa el 100% de la altura visual (`h-screen`) y los controles de Zoom se movieron a la esquina inferior derecha.
* **Concepto UX:** *Ley de Fitts.* Al colocar los botones en la "Zona de Pulgar" (zona de fácil alcance en móviles), reducimos la carga cognitiva y el esfuerzo físico del usuario.
* **Justificación:** Un mapa de pantalla completa permite una inmersión total sin distracciones.



---

## 🟡 Actividad 3: Micro-interacciones y Feedback
**Objetivo:** Confirmar al usuario que sus acciones están siendo procesadas.

* **Decisión de Diseño:** Se añadió un marcador temporal opaco y un "Toast" (notificación flotante) con un spinner de carga.
* **Concepto UX:** *Visibilidad del Estado del Sistema.* El usuario recibe feedback visual instantáneo tras el clic, eliminando la duda de si la aplicación "se trabó".
* **Justificación:** El uso de un "estado optimista" (mostrar el marcador antes de recibir respuesta del servidor) hace que la app se sienta más rápida.

---

## 🔴 Actividad 4: Accesibilidad (A11y) y Estructura
**Objetivo:** Hacer la herramienta usable para personas con distintas capacidades.

* **Decisión de Diseño:** Implementación de una interfaz dual: **Mapa + Lista lateral.**
* **Concepto UX:** *Diseño Inclusivo.* Los botones incluyen atributos `aria-label`. La lista lateral permite navegar por los puntos usando texto, lo cual es compatible con lectores de pantalla.
* **Justificación:** La sincronización (FlyTo) entre la lista y el mapa ayuda a mantener la orientación espacial del usuario.



---

## 🟣 Actividad 5: Refinamiento de Lógica (Final)
**Objetivo:** Corregir errores de persistencia y mejorar la robustez del código.

* **Decisión de Diseño:** Se cambió la inyección de HTML por la creación de elementos mediante el DOM (`document.createElement`).
* **Solución Técnica:** Se implementó un arreglo de objetos (`savedMarkers`) para gestionar múltiples puntos y permitir el borrado individual.
* **Justificación:** Esto resolvió el problema de los parámetros de coordenadas mal formateados y permitió que el mapa retuviera todos los puntos marcados.

---

### Resumen de Evolución
TiaRuta pasó de ser un simple mapa estático a una herramienta interactiva que respeta los estándares modernos de **UX (User Experience)** y **A11y (Accessibility)**.