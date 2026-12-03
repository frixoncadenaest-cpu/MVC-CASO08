# POO II - Aplicaciones de Escritorio con Qt Designer y MVC

Proyecto desarrollado en pareja aplicando el patrón arquitectónico **Modelo - Vista - Controlador (MVC)** con **Python**, **PyQt6** y **Qt Designer**.

## Integrantes
* **   Frixon Cadena**
* **   Alex Lumbi **

## Caso Asignado
* **Caso 08:** Sistema de Gestión de Inventario y Ventas de Papelería.

---

## Preguntas de Comprensión (Parte 1)

1. **¿Qué hace cada archivo: `modelo.py`, `vista.py`, `controlador.py`, `main.py` y el `.ui`?**
   `modelo.py` gestiona los datos, validaciones y persistencia; el `.ui` define el diseño visual y `vista.py` lo carga y manipula sus controles. `controlador.py` conecta los eventos de la vista con el modelo, y `main.py` inicializa e integra las tres capas.

2. **¿Por qué el modelo no importa nada de PyQt?**
   Para mantener independencia total de la interfaz gráfica (bajo acoplamiento), permitiendo reutilizar la misma lógica de negocio en consola, web o escritorio sin modificarla.

3. **¿Para qué sirve el `objectName` y qué pasa si no coincide con el código?**
   Es el identificador único de cada widget para acceder a él desde Python; si no coincide exactamente con el código, el programa lanza un `AttributeError` al ejecutarse.

4. **¿Qué devuelve `validar()` y cómo usa la vista esa información?**
   Devuelve un booleano junto con los campos con error y mensajes explicativos; la vista usa esa información para resaltar los campos inválidos en rojo y mostrar alertas con `QMessageBox`.

---

## Cómo Ejecutar los Programas

1. Instalar la librería gráfica:
   ```bash
   pip install PyQt6
   ```
2. **Ejemplo Registro de Estudiantes (`registro_mvc`):**
   ```bash
   cd registro_mvc
   python main.py
   ```
3. **Caso 08 - Papelería (`caso_08`):**
   ```bash
   cd caso_08
   python main.py
   ```

---

## Trabajo Realizado por Cada Integrante
* **Frixon Cadena:** Diseño de interfaces gráficas en Qt Designer (`ventanaVisual.ui` y `ventana_papeleria.ui`), carga de hojas de estilo y programación de las vistas (`vista.py`, `vista_gui.py`) y controladores.
* **Alex Lumbi:** Implementación y ajuste de modelos y persistencia (`modelo.py`, `articulo.py`, `venta.py`, `papeleria.py`), ejecución de pruebas funcionales, capturas y documentación (`README.md`).

---

## Capturas de Pruebas

### 1. Registro de Estudiantes (`registro_mvc` - Diapositiva 18)
* **Prueba 1 (Guardar con campos vacíos -> campos en rojo):**
  ![Prueba 1 Estudiantes](Capturas/est_1.png)
* **Prueba 2 (Celular inválido -> validación 10 dígitos y empezar con 09):**
  ![Prueba 2 Estudiantes](Capturas/est_2.png)
* **Prueba 3 (Guardar dos estudiantes -> aparecen en la tabla):**
  ![Prueba 3 Estudiantes](Capturas/est_3.png)
* **Prueba 4 (Repetir cédula -> aviso de cédula repetida):**
  ![Prueba 4 Estudiantes](Capturas/est_4.png)
* **Prueba 5 (Eliminar uno, cerrar y abrir -> persistencia):**
  ![Prueba 5 Estudiantes](Capturas/est_5.png)

### 2. Caso 08 - Sistema de Papelería (`caso_08`)
* **Prueba 1**
  ![Prueba 1 Papelería](Capturas/pap_1.png)
* **Prueba 2**
  ![Prueba 2 Papelería](Capturas/pap_2.png)
* **Prueba 3**
  ![Prueba 3 Papelería](Capturas/pap_3.png)
* **Prueba 4**
  ![Prueba 4 Papelería](Capturas/pap_4.png)
* **Prueba 5**
  ![Prueba 5 Papelería](Capturas/pap_5.png)
