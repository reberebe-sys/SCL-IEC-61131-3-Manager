from sqlalchemy.orm import Session
from main import SessionLocal, SCLProgram
import datetime

def populate():
    db = SessionLocal()
    
    # Check if we already have data
    if db.query(SCLProgram).count() > 0:
        print("Database already has examples.")
        return

    examples = [
        {
            "name": "Control_Motor_Basico",
            "description": "Lógica de arranque/paro con enclavamiento",
            "code": """// Control de motor estándar
#Motor_Run := (#Start OR #Motor_Run) AND NOT #Stop;
#Status_LED := #Motor_Run;
"""
        },
        {
            "name": "Escalado_Analogico",
            "description": "Conversión de valor 0-27648 a escala real",
            "code": """// Escalado de señal 4-20mA
#Temp_Real := (DINT_TO_REAL(WORD_TO_DINT(#Input_Raw)) / 27648.0) * (#Max - #Min) + #Min;

IF #Temp_Real > #High_Limit THEN
    #Alarm := TRUE;
ELSE
    #Alarm := FALSE;
END_IF;
"""
        },
        {
            "name": "Secuenciador_Pasos",
            "description": "Uso de CASE para control de estados",
            "code": """REGION Control Secuencial
CASE #Estado OF
    10: // Inicio
        #Pistón_A := TRUE;
        IF #Sensor_A THEN
            #Estado := 20;
        END_IF;
        
    20: // Espera
        #Temporizador.IN := TRUE;
        IF #Temporizador.Q THEN
            #Estado := 30;
        END_IF;
        
    30: // Fin
        #Pistón_A := FALSE;
        #Estado := 10;
END_CASE;
END_REGION;
"""
        }
    ]

    for ex in examples:
        db_program = SCLProgram(
            name=ex["name"],
            description=ex["description"],
            code=ex["code"],
            created_at=datetime.datetime.utcnow()
        )
        db.add(db_program)
    
    db.commit()
    print("Database populated with SCL examples.")
    db.close()

if __name__ == "__main__":
    populate()
