from curso import Curso


class CursoGrabado(Curso):
    def resumen(self) -> str:
        """Redefine resumen indicando modalidad asíncrona."""
        return (
            f"{super().resumen()} | Modalidad: Grabado "
            f"(avanzas a tu propio ritmo, sin horario fijo)"
        )


class CursoEnVivo(Curso):
    def __init__(self, titulo: str, nivel: str, horario: str, plataforma: str, cupo_max: int):
        super().__init__(titulo, nivel)
        self.horario = horario
        self.plataforma = plataforma
        self.cupo_max = cupo_max

    def inscribir(self, nombre_estudiante: str) -> bool:
        """Valida que haya cupo disponible antes de delegar la inscripción a la clase base."""
        if len(self._inscritos) >= self.cupo_max:
            return False
        return super().inscribir(nombre_estudiante)

    def resumen(self) -> str:
        """Redefine resumen incluyendo horario, plataforma y ocupación de cupos."""
        return (
            f"{super().resumen()}/{self.cupo_max} | Modalidad: En vivo "
            f"por {self.plataforma} ({self.horario})"
        )