# Estándar IEC 61131-3 y SCL (Siemens)

El Structured Control Language (SCL) es un lenguaje de programación de alto nivel basado en texto, utilizado principalmente en los PLC de Siemens (S7-1200, S7-1500). Está basado en el estándar **IEC 61131-3 Structured Text (ST)**.

## Reglas Principales de Sintaxis

1. **Declaración de Variables**:
   - Variables Locales: `#nombre_variable`
   - Variables Globales (Tags): `"nombre_tag"`
   - Asignación: `:=` (Ejemplo: `#MotorOn := TRUE;`)

2. **Estructuras de Control**:
   - **IF**:
     ```scl
     IF #Condicion THEN
         // Código
     ELSIF #OtraCondicion THEN
         // Código
     ELSE
         // Código
     END_IF;
     ```
   - **CASE**:
     ```scl
     CASE #Estado OF
         1: // Acción
         2: // Acción
         ELSE: // Por defecto
     END_CASE;
     ```
   - **Bucles**:
     - `FOR #i := 1 TO 10 DO ... END_FOR;`
     - `WHILE #Condicion DO ... END_WHILE;`
     - `REPEAT ... UNTIL #Condicion END_REPEAT;`

3. **Bloques**:
   - FC (Functions): No retienen memoria.
   - FB (Function Blocks): Tienen DB de instancia asociado para memoria persistente.

4. **Comentarios**:
   - Una línea: `//`
   - Bloque: `(* comentario *)`

5. **Terminación**:
   - Cada sentencia termina obligatoriamente con punto y coma (`;`).
