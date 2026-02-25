# Informe de Investigación: Estándar IEC 61131-3 y Siemens SCL

## 1. Introducción al Estándar IEC 61131-3
El estándar internacional **IEC 61131-3** define los lenguajes de programación para controladores lógicos programables (PLC). Su objetivo es estandarizar la programación industrial, permitiendo que el conocimiento sea transferible entre diferentes fabricantes.

El estándar define 5 lenguajes:
1.  **LAD (Ladder Diagram)**: Esquema de contactos.
2.  **FBD (Function Block Diagram)**: Lenguaje de bloques de funciones.
3.  **ST (Structured Text)**: Lenguaje textual de alto nivel (el foco de este proyecto).
4.  **IL (Instruction List)**: Lista de instrucciones similar al ensamblador (depreciado en ediciones recientes).
5.  **SFC (Sequential Function Chart)**: Diagramas de funciones secuenciales.

## 2. Siemens SCL (Structured Control Language)
SCL es la implementación de Siemens del lenguaje **Structured Text (ST)**. Se utiliza principalmente en las CPUs S7-1200 y S7-300/400/1500 dentro del entorno TIA Portal.

### Características Clave en Siemens:
- **Optimización para S7-1500**: SCL es el lenguaje nativo para las nuevas arquitecturas, superando en rendimiento a LAD/FBD en cálculos matemáticos complejos y manejo de datos.
- **Integración con DBs**: Acceso directo a bloques de datos globales y de instancia.
- **Manejo de Variantes**: Soporte para el tipo de datos `VARIANT`, permitiendo programación genérica.
- **Uso de '#' y '"'**: 
    - `#` identifica variables locales.
    - `"` identifica variables globales (Tags) o bloques.

## 3. Comparativa: ST Estándar vs. Siemens SCL
Aunque SCL sigue la norma IEC, Siemens añade extensiones propietarias:
- **AT Construct**: Permite superponer vistas de datos (p.e., ver un `DWord` como un `Array of Bool`).
- **REGION**: Permite agrupar secciones de código para colapsarlas en el editor de TIA Portal.
- **Instrucciones Propietarias**: Acceso a hardware específico de Siemens (mensajería, diagnóstico de red, etc.).

## 4. Estructura de un Programa SCL Profesional
Un bloque SCL en Siemens se divide en:
1.  **Cabecera**: Define el tipo de bloque (FC, FB, OB), nombre y metadatos.
2.  **Interfaz (VAR_...)**: Definición de entradas, salidas, estáticas y temporales.
3.  **Cuerpo (BEGIN...END)**: La lógica algorítmica.

## 5. Mejores Prácticas de Programación
- **Nombres simbólicos**: Evitar el direccionamiento absoluto (`%M0.0`).
- **Comentarios embebidos**: Uso de `//` para explicar la intención de algoritmos complejos.
- **Modularidad**: Encapsular lógica repetitiva en FB/FC para facilitar el mantenimiento y cumplir con el concepto "DRY" (Don't Repeat Yourself).
