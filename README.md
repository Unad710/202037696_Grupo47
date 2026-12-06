# 202037696_Grupo47 – Sistema integrado de supervisión de una planta solar

Proyecto final (Tarea 5) del curso **Lenguajes Interpretados (202037696)** de la
UNAD. Integra en un solo sistema de software los módulos desarrollados durante
el periodo:

| Módulo | Origen | Función |
|---|---|---|
| `src/planta_solar/seguridad.py` | Tarea 1, caso 5 | Autoriza el mantenimiento con el operador lógico `and` |
| `src/planta_solar/control_baterias.py` | Tarea 2, escenario 5 | Control del banco de baterías de 24 V medido con el INA219 |
| `src/planta_solar/mapa_registros.py` | Tarea 3, escenario 5 | Diccionario anidado de registros del controlador Phocos MPPT |
| `src/main.py` | Integración | Ejecuta la secuencia completa de supervisión |
| `src/benchmark_cpu.py` | Optimización | Compara el tiempo de CPU de la versión base y la optimizada |

La carpeta `legacy/` conserva el código tal como se entregó en las Tareas 1 a 3,
como referencia para la auditoría PEP 8.

## Autor y roles

Trabajo desarrollado de forma individual por **Carlos Enrique Hernández
Fernández**, quien asumió los roles de Líder de Integración, Auditor PEP 8,
Redactor Técnico y Revisor de Calidad.

## Ejecución

```bash
python tests/test_sistema.py      # pruebas
cd src
python main.py                    # sistema integrado (mensajes cortos)
python main.py --detallado        # mensajes detallados para el operario
python benchmark_cpu.py           # medición de CPU
```

En Google Colab se puede usar el cuaderno `notebooks/ejecucion_colab.ipynb`.

## Auditoría PEP 8

```bash
pycodestyle legacy/        # código original: 9 infracciones
pycodestyle src tests      # sistema integrado: 0 infracciones
```

Reglas unificadas: indentación de 4 espacios, nombres en `snake_case`,
constantes en MAYÚSCULAS, líneas de máximo 79 caracteres, dos espacios antes
de los comentarios en línea y docstrings en cada función.

## Optimización de CPU

`benchmark_cpu.py` procesa 100.000 lecturas simuladas y reporta la mediana de
5 corridas con `time.process_time()`. La versión optimizada elimina el `print`
por lectura (los mensajes se acumulan y se escriben una vez), reemplaza la
búsqueda lineal del registro por un índice inverso O(1) y usa variables
locales dentro del ciclo.

## Accesibilidad (DUA)

- Umbrales concentrados en el diccionario `CONFIGURACION`, editables sin tocar la lógica.
- Mensajes en dos niveles: corto con código (`[OK]`, `[E1]`, `[E2]`, `[E3]`) y detallado (`--detallado`).
- Los estados se comunican con texto y códigos, sin depender de colores.
- Los registros se consultan por dirección (`0x10`, `10h`) o por nombre (`battery`).
