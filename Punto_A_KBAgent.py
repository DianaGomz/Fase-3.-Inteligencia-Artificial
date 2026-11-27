
"""
PUNTO A - KB-AGENT PARA DESPLIEGUE SEGURO CLOUD

Este programa implementa un agente basado en conocimiento
que verifica las condiciones necesarias para autorizar el
despliegue de un microservicio en producción.
"""

# ==========================================================
# BLOQUE 1. DEFINICIÓN DE LA REGLA DE CONOCIMIENTO
# ==========================================================
# Esta clase representa las reglas lógicas del sistema.
# Cada regla contiene un nombre, un conjunto de premisas
# (condiciones que deben cumplirse) y una conclusión
# que se obtiene cuando todas las premisas son verdaderas.

class ReglaConocimiento:
    def __init__(self, nombre, premisas, conclusion):
        self.nombre = nombre
        self.premisas = set(premisas)
        self.conclusion = conclusion


# ==========================================================
# BLOQUE 2. CONSTRUCCIÓN DE LA BASE DE CONOCIMIENTO
# ==========================================================
# Esta clase almacena los hechos y las reglas del sistema.
# También implementa las operaciones TELL para incorporar
# información, Modus Ponens para realizar inferencias y
# ASK para consultar si una conclusión está respaldada.

class BaseDeConocimiento:
    def __init__(self):
        self.hechos = set()
        self.reglas = []

    # TELL: incorpora un nuevo hecho a la base de conocimiento.
    def tell_hecho(self, h):
        self.hechos.add(h)
        print("[TELL] Hecho:", h)

    # TELL: registra una regla lógica en la base de conocimiento.
    def tell_regla(self, r):
        self.reglas.append(r)
        print("[TELL] Regla:", r.nombre)

    # MOTOR DE INFERENCIA: aplica Modus Ponens mediante
    # encadenamiento hacia adelante.
    # Revisa las reglas repetidamente hasta que no se
    # puedan obtener nuevas conclusiones.
    def ejecutar_inferencia(self):
        cambio = True

        while cambio:
            cambio = False

            for r in self.reglas:
                # Comprueba si todas las premisas de una regla
                # están presentes en los hechos registrados.
                if r.premisas.issubset(self.hechos) and r.conclusion not in self.hechos:
                    # Si se cumplen las premisas, agrega
                    # la conclusión como un nuevo hecho.
                    self.hechos.add(r.conclusion)
                    cambio = True

                    print("[MODUS PONENS]", r.nombre, "=>", r.conclusion)

    # ASK: consulta si un hecho o conclusión existe
    # dentro de la base de conocimiento.
    def ask(self, q):
        ok = q in self.hechos
        print("[ASK]", q, "=>", "SI" if ok else "NO")
        return ok


# ==========================================================
# BLOQUE 3. DEFINICIÓN DEL AGENTE BASADO EN CONOCIMIENTO
# ==========================================================
# El agente recibe la base de conocimiento y se encarga
# de percibir los datos del entorno y seleccionar una acción
# según las conclusiones obtenidas por el motor de inferencia.

class AgenteBasadoEnConocimiento:
    def __init__(self, kb):
        self.kb = kb

    # PERCEPCIÓN: recibe los hechos iniciales del escenario
    # y los incorpora mediante la operación TELL.
    def percibir(self, hechos):
        for h in hechos:
            self.kb.tell_hecho(h)

    # DECISIÓN: ejecuta las inferencias y consulta si
    # el despliegue está autorizado y si MFA está activa.
    def decidir_accion(self):
        self.kb.ejecutar_inferencia()

        t = self.kb.ask("DespliegueProduccionAutorizado")
        u = self.kb.ask("MFAActiva")

        # El despliegue se considera autorizado si ambas
        # condiciones se encuentran presentes en la KB.
        print(
            "RESULTADO:",
            "DESPLIEGUE AUTORIZADO" if t and u
            else "DESPLIEGUE NO AUTORIZADO"
        )


# ==========================================================
# BLOQUE 4. INICIALIZACIÓN Y REGISTRO DE LAS REGLAS
# ==========================================================
# Se crea la base de conocimiento y se registran las tres
# reglas del escenario de despliegue seguro en Cloud.
#
# A1: Pruebas y seguridad aprobadas -> Preproducción.
# A2: Preproducción y aprobación del líder -> Producción.
# A3: Producción autorizada -> MFA activa.

def ejecutar():
    kb = BaseDeConocimiento()

    for r in [
        ReglaConocimiento(
            "A1 - Habilitar preproduccion",
            ["PruebasUnitariasOK", "ValidacionSeguridadOK"],
            "PreproduccionHabilitada"
        ),
        ReglaConocimiento(
            "A2 - Autorizar produccion",
            ["PreproduccionHabilitada", "AprobacionLiderTecnico"],
            "DespliegueProduccionAutorizado"
        ),
        ReglaConocimiento(
            "A3 - Activar MFA",
            ["DespliegueProduccionAutorizado"],
            "MFAActiva"
        )
    ]:
        kb.tell_regla(r)

    # Se crea el agente y se le entrega la base de conocimiento.
    agente = AgenteBasadoEnConocimiento(kb)

    # Se registran los perceptos iniciales:
    # pruebas unitarias aprobadas, validación de seguridad
    # aprobada y aprobación del líder técnico.
    agente.percibir([
        "PruebasUnitariasOK",
        "ValidacionSeguridadOK",
        "AprobacionLiderTecnico"
    ])

    # Se ejecuta el proceso de razonamiento y decisión.
    agente.decidir_accion()


# ==========================================================
# BLOQUE 5. PUNTO DE ENTRADA DEL PROGRAMA
# ==========================================================
# Esta condición permite ejecutar la función principal
# cuando el archivo se inicia directamente desde Python.

if __name__ == "__main__":
    ejecutar()
