
"""
PUNTO B - SIGEF
AGENTE BASADO EN CONOCIMIENTO

Sistema Inteligente de Gestión de Flota.
Este programa simula la priorización del mantenimiento
preventivo de los taxis mediante reglas lógicas,
Modus Ponens y encadenamiento hacia adelante.
"""


# ==========================================================
# BLOQUE 1. DEFINICIÓN DE LAS REGLAS DE CONOCIMIENTO
# ==========================================================
# Se crea la clase ReglaConocimiento para representar las
# reglas declarativas del sistema.
# Cada regla contiene premisas (condiciones) y una
# consecuencia que se obtiene cuando todas se cumplen.

class ReglaConocimiento:
    """Regla SI premisas ENTONCES consecuencia."""

    def __init__(self, nombre, premisas, consecuencia):
        self.nombre = nombre
        self.premisas = set(premisas)
        self.consecuencia = consecuencia


# ==========================================================
# BLOQUE 2. BASE DE CONOCIMIENTO Y MOTOR DE INFERENCIA
# ==========================================================
# Esta clase almacena los hechos y las reglas de SIGEF.
# Implementa TELL para registrar información, ASK para
# consultar conclusiones y Modus Ponens para inferir
# nuevos hechos mediante encadenamiento hacia adelante.

class BaseDeConocimiento:
    """Almacena hechos/reglas y aplica Modus Ponens."""

    def __init__(self):
        self.hechos = set()
        self.reglas = []

    # TELL: registra un percepto verdadero en la KB.
    def tell_hecho(self, hecho):
        """TELL: incorpora un percepto verdadero."""
        if hecho not in self.hechos:
            self.hechos.add(hecho)
            print("[TELL -> KB] Hecho:", hecho)

    # TELL: incorpora una nueva regla declarativa.
    def tell_regla(self, regla):
        """TELL: incorpora una regla declarativa."""
        self.reglas.append(regla)
        print("[TELL -> KB] Regla:", regla.nombre)

    # MOTOR DE INFERENCIA:
    # Revisa las reglas y comprueba si sus premisas
    # están contenidas en la base de conocimiento.
    # Cuando se cumplen, agrega la consecuencia como
    # un nuevo hecho. Repite el proceso hasta que
    # no se generan nuevas conclusiones.
    def ejecutar_inferencia(self):
        """Aplica reglas hasta que no se generan hechos nuevos."""
        cambio = True

        while cambio:
            cambio = False

            for r in self.reglas:
                if r.premisas.issubset(self.hechos) and r.consecuencia not in self.hechos:
                    self.hechos.add(r.consecuencia)
                    cambio = True

                    print("\n[MODUS PONENS / FORWARD CHAINING]")
                    print("Regla aplicada:", r.nombre)
                    print("Conclusion inferida:", r.consecuencia)

    # ASK: consulta si una conclusión se encuentra
    # registrada o fue deducida por el motor de inferencia.
    def ask(self, consulta):
        """Consulta si una conclusion pertenece a la KB."""
        ok = consulta in self.hechos
        print("[ASK]", consulta, "=>", "SI" if ok else "NO")
        return ok


# ==========================================================
# BLOQUE 3. DEFINICIÓN DEL AGENTE Y TOMA DE DECISIONES
# ==========================================================
# El agente recibe los perceptos del entorno mediante
# percibir(). Después ejecuta el motor de inferencia y
# consulta mediante ASK si debe generar una alerta
# prioritaria y recomendar una inspección técnica.

class AgenteBasadoEnConocimiento:
    """Recibe perceptos, actualiza KB y selecciona acciones."""

    def __init__(self, kb):
        self.kb = kb
        self.paso_tiempo = 0

    # PERCEPCIÓN: recibe los datos del vehículo y registra
    # únicamente los hechos cuyo valor es verdadero.
    def percibir(self, perceptos):
        """Registra los perceptos del instante."""
        print(f"\n[T={self.paso_tiempo}] PERCEPCION")

        for hecho, valor in perceptos.items():
            if valor:
                self.kb.tell_hecho(hecho)

    # DECISIÓN: ejecuta las inferencias y consulta
    # si existen conclusiones de alerta e inspección.
    # Si ambas están presentes, selecciona la acción
    # de mantenimiento prioritario.
    def decidir_accion(self):
        """Ejecuta inferencia y consulta acciones con ASK."""

        self.kb.ejecutar_inferencia()

        alerta = self.kb.ask("AlertaPrioritaria_TLV715")
        inspeccion = self.kb.ask("InspeccionTecnica_TLV715")

        if alerta and inspeccion:
            print("[DECISION] ALERTA DE MANTENIMIENTO PRIORITARIO")
            print("[ACCION] Priorizar revision e inspeccion del TLV 715")
            accion = "Mantenimiento prioritario TLV715"
        else:
            print("[DECISION] Sin alerta critica; seguimiento preventivo")
            accion = None

        self.paso_tiempo += 1
        return accion


# ==========================================================
# BLOQUE 4. CREACIÓN DEL AGENTE Y REGISTRO DE REGLAS
# ==========================================================
# Se construye la base de conocimiento y se registran
# las tres reglas principales del proyecto SIGEF.
#
# R1: tarea del motor pendiente y riesgo alto ->
#     mantenimiento prioritario.
# R2: mantenimiento prioritario y vehículo de SIGEF ->
#     alerta prioritaria.
# R3: alerta prioritaria -> recomendación de inspección.

def crear_agente_sigef():
    """Construye KB y registra las tres reglas SIGEF."""

    kb = BaseDeConocimiento()

    kb.tell_regla(ReglaConocimiento(
        "R1: pendiente y riesgo alto",
        ["Motor_TLV715_Pendiente", "Riesgo_Alto_TLV715"],
        "MantenimientoPrioritario_TLV715"
    ))

    kb.tell_regla(ReglaConocimiento(
        "R2: prioridad y vehiculo de flota",
        ["MantenimientoPrioritario_TLV715", "Vehiculo_TLV715_FlotaSIGEF"],
        "AlertaPrioritaria_TLV715"
    ))

    kb.tell_regla(ReglaConocimiento(
        "R3: alerta genera inspeccion",
        ["AlertaPrioritaria_TLV715"],
        "InspeccionTecnica_TLV715"
    ))

    return AgenteBasadoEnConocimiento(kb)


# ==========================================================
# BLOQUE 5. SIMULACIÓN DE LOS INSTANTES t=0 Y t=1
# ==========================================================
# Se ejecutan dos escenarios para observar cómo cambia
# la decisión del agente según los perceptos recibidos.
#
# t=0: TLW 649 presenta una tarea pendiente de bajo riesgo.
# No se cumplen las premisas de las reglas de prioridad.
#
# t=1: TLV 715 presenta mantenimiento del motor pendiente
# y riesgo alto. Se activan R1, R2 y R3, generando una
# alerta prioritaria y una recomendación de inspección.

def ejecutar_sigef():
    """Demuestra t=0 sin alerta critica y t=1 con alerta."""

    print("=" * 62 + "\nSIGEF - GESTION INTELIGENTE DE FLOTA\n" + "=" * 62)

    agente = crear_agente_sigef()

    # SIMULACIÓN t=0: tarea de bajo riesgo del TLW 649.
    print("\n--- SIMULACION t=0: tarea de bajo riesgo ---")

    agente.percibir({
        "AireAcondicionado_TLW649_Pendiente": True,
        "RiesgoBajo_TLW649": True,
        "Vehiculo_TLW649_FlotaSIGEF": True
    })

    resultado0 = agente.decidir_accion()

    print(
        "RESULTADO t=0:",
        resultado0 or "Sin alerta critica; seguimiento preventivo"
    )

    # SIMULACIÓN t=1: tarea de riesgo alto del TLV 715.
    print("\n--- SIMULACION t=1: tarea de riesgo alto ---")

    agente.percibir({
        "Motor_TLV715_Pendiente": True,
        "Riesgo_Alto_TLV715": True,
        "Vehiculo_TLV715_FlotaSIGEF": True
    })

    resultado1 = agente.decidir_accion()

    print("RESULTADO t=1:", resultado1 or "Sin accion")

    # Se muestran los hechos almacenados y las conclusiones
    # obtenidas durante las dos simulaciones.
    print("\n--- HECHOS FINALES DE LA KB ---")

    for h in sorted(agente.kb.hechos):
        print("-", h)


# ==========================================================
# EJECUCIÓN PRINCIPAL DEL PROGRAMA
# ==========================================================
# Esta condición permite ejecutar la simulación SIGEF
# cuando el archivo se inicia directamente desde Python.

if __name__ == "__main__":
    ejecutar_sigef()
