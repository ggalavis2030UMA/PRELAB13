from tipos_curso import CursoGrabado, CursoEnVivo


def main():
    curso_python = CursoGrabado("Python Fundamentos", "principiante")
    curso_web = CursoEnVivo(
        titulo="Desarrollo Web con APIs",
        nivel="intermedio",
        horario="Jueves 19:00",
        plataforma="Zoom",
        cupo_max=2,
    )
    curso_git = CursoGrabado("Git y GitHub desde Cero", "principiante")

    print("=== PRUEBAS DE INSCRIPCIÓN ===")
    print("Inscribir Ana en Python:", curso_python.inscribir("Ana Gómez"))
    print("Inscribir Ana duplicada en Python:", curso_python.inscribir("Ana Gómez"))
    print("Inscribir nombre vacío en Python:", curso_python.inscribir("   "))

    print("\nInscribir Luis en Web (cupo 1/2):", curso_web.inscribir("Luis Pérez"))
    print("Inscribir Marta en Web (cupo 2/2):", curso_web.inscribir("Marta Díaz"))
    print("Inscribir Carlos en Web (excede cupo):", curso_web.inscribir("Carlos Ruiz"))

    lista_externa = curso_web.obtener_inscritos()
    lista_externa.append("Intruso")
    print("Inscritos reales en Web tras intentar alterar copia:", curso_web.obtener_inscritos())

    print("\n=== RESUMEN POLIMÓRFICO DE CURSOS ===")
    cursos = [curso_python, curso_web, curso_git]
    for curso in cursos:
        print(curso.resumen())

    print("\n=== FILTRADO POR NIVEL 'principiante' ===")
    cursos_principiante = [c for c in cursos if c.nivel == "principiante"]
    print(f"Cursos de nivel principiante encontrados: {len(cursos_principiante)}")
    for c in cursos_principiante:
        print(f"- {c.titulo}")


if __name__ == "__main__":
    main()