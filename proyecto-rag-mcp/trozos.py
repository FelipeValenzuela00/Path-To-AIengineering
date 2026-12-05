"""Paso 1 (tuyo): partir un documento en trozos que se puedan buscar."""


def partir(texto: str, tamano: int = 500, solapamiento: int = 100) -> list[str]:
    """Parte `texto` en trozos de como mucho `tamano` caracteres.

    Cada trozo empieza `tamano - solapamiento` caracteres después del anterior,
    así una idea que cae en el borde aparece completa en algún trozo.
    En cuanto un trozo llega al final del texto se termina: no agrega otro trozo
    que ya quedó entero dentro del anterior. No devuelve trozos vacíos.
    Lanza ValueError si `solapamiento >= tamano`.
    Pista: es tu `generar_trozos` de la semana 2, con un paso distinto del tamaño.
    """
    resultado = []
    if solapamiento >= tamano:
        raise ValueError

    for i in range(0, len(texto), tamano - solapamiento):
        resultado.append(texto[i : i + tamano])
        if i + tamano >= len(texto):
            break

    return resultado
