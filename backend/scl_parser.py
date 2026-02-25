import re

class SCLValidator:
    def __init__(self, code: str):
        self.code = code
        self.errors = []

    def validate(self):
        self.errors = []
        # Pre-process: remove comments for cleaner validation
        code_clean = re.sub(r'//.*', '', self.code)
        code_clean = re.sub(r'\(\*[\s\S]*?\*\)', '', code_clean)
        
        self._check_semicolons(code_clean)
        self._check_block_ends(code_clean)
        self._check_assignments(code_clean)
        self._check_regions(code_clean)
        self._check_var_blocks(code_clean)
        
        return {
            "is_valid": len(self.errors) == 0,
            "errors": self.errors
        }

    def _check_var_blocks(self, code):
        # Check if VAR blocks are closed
        vars_open = len(re.findall(r'\bVAR(_INPUT|_OUTPUT|_IN_OUT|_TEMP|_STAT)?\b', code, re.IGNORECASE))
        vars_close = len(re.findall(r'\bEND_VAR\b', code, re.IGNORECASE))
        if vars_open > vars_close:
            self.errors.append(f"Falta 'END_VAR' para cerrar bloque de variables ({vars_open} abiertos, {vars_close} cerrados)")

    def _check_regions(self, code):
        regions = len(re.findall(r'\bREGION\b', code, re.IGNORECASE))
        end_regions = len(re.findall(r'\bEND_REGION\b', code, re.IGNORECASE))
        if regions != end_regions:
            self.errors.append(f"Falta 'END_REGION' ({regions} abiertos, {end_regions} cerrados)")

    def _check_semicolons(self, code):
        lines = code.split('\n')
        for i, line in enumerate(lines):
            line = line.strip()
            if not line or any(line.upper().startswith(kw) for kw in ['IF', 'FOR', 'WHILE', 'CASE', 'ELSIF', 'ELSE', 'THEN', 'DO', 'OF', 'VAR', 'END_VAR', 'REGION', 'END_REGION', 'BEGIN', 'FUNCTION', 'DATA_BLOCK']):
                continue
            
            if not line.endswith(';'):
                # Endings that strictly need ; in SCL
                if any(line.upper().startswith(kw) for kw in ['END_IF', 'END_FOR', 'END_WHILE', 'END_CASE', 'END_STRUCT', 'RETURN', 'EXIT', 'GOTO']):
                    self.errors.append(f"Línea {i+1}: Falta ';' después de {line.split()[0]}")
                elif ':=' in line or '(' in line: # Assignments or function calls
                    self.errors.append(f"Línea {i+1}: Falta ';' al final de la sentencia")

    def _check_block_ends(self, code):
        blocks = {
            r'\bIF\b': r'\bEND_IF\b',
            r'\bFOR\b': r'\bEND_FOR\b',
            r'\bWHILE\b': r'\bEND_WHILE\b',
            r'\bCASE\b': r'\bEND_CASE\b'
        }
        for start, end in blocks.items():
            s_count = len(re.findall(start, code, re.IGNORECASE))
            e_count = len(re.findall(end, code, re.IGNORECASE))
            if s_count != e_count:
                self.errors.append(f"Desequilibrio en bloque {start.strip(r'\\b')}: {s_count} abrerturas vs {e_count} cierres")

    def _check_assignments(self, code):
        lines = self.code.split('\n')
        for i, line in enumerate(lines):
            line = line.strip()
            if not line or line.startswith('//') or line.startswith('(*') or line.endswith('*)'):
                continue
            
            # Keywords that don't need semicolon at the end
            if any(line.upper().startswith(kw) for kw in ['IF', 'FOR', 'WHILE', 'CASE', 'ELSIF', 'ELSE', 'THEN', 'DO', 'OF']):
                continue
            
            # Endings that don't need semicolon (sometimes covered by keyword check but being explicit)
            if any(line.upper() == kw for kw in ['BEGIN', 'THEN', 'DO', 'ELSE']):
                continue

            if not line.endswith(';'):
                # Check if it's a block end (these DO need semicolon in SCL: END_IF;)
                if any(line.upper().startswith(kw) for kw in ['END_IF', 'END_FOR', 'END_WHILE', 'END_CASE', 'END_STRUCT']):
                    if not line.endswith(';'):
                         self.errors.append(f"Error en línea {i+1}: Falta ';' al final de {line}")
                elif not line.upper().startswith('VAR') and not line.upper().startswith('END_VAR'):
                    self.errors.append(f"Error en línea {i+1}: Falta ';' al final de la sentencia")

    def _check_block_ends(self):
        # Very basic block balancing
        blocks = {
            'IF': 'END_IF',
            'FOR': 'END_FOR',
            'WHILE': 'END_WHILE',
            'CASE': 'END_CASE',
            'VAR': 'END_VAR'
        }
        
        # This is a bit naive because it doesn't handle nesting perfectly with simple count, 
        # but it's a start for a "checker".
        for start, end in blocks.items():
            start_count = len(re.findall(f'\\b{start}\\b', self.code, re.IGNORECASE))
            end_count = len(re.findall(f'\\b{end}\\b', self.code, re.IGNORECASE))
            
            if start_count > end_count:
                self.errors.append(f"Bloque {start} no cerrado. Se esperaba {end}")
            elif end_count > start_count:
                self.errors.append(f"Cierre {end} sin bloque {start} correspondiente")

    def _check_assignments(self):
        # SCL uses := not = for assignment
        lines = self.code.split('\n')
        for i, line in enumerate(lines):
            # Simple check for = where it should probably be :=
            # This is tricky because = is used for comparisons
            # We look for something like "var = val;" which is likely an error
            match = re.search(r'^\s*[\w#"]+\s*=\s*[^=].*;', line)
            if match and ':=' not in line:
                self.errors.append(f"Error en línea {i+1}: Posible uso de '=' en lugar de ':=' para asignación")

def validate_scl(code: str):
    validator = SCLValidator(code)
    return validator.validate()
