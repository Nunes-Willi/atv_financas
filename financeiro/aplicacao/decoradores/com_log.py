
from typing import Callable


class ComLog:

    def __init__(self, caso_de_uso, registrar: Callable[[str], None]):
        self._caso_de_uso = caso_de_uso
        self._registrar = registrar

    def executar(self, *args, **kwargs):
        self._registrar("Iniciando importação de extrato.")

        try:
            resultado = self._caso_de_uso.executar(*args, **kwargs)

            self._registrar(
                f"Importação concluída: {len(resultado)} "
                "lançamento(s) importado(s)."
            )

            return resultado

        except Exception as erro:
            self._registrar(
                f"Falha na importação: {type(erro).__name__}: {erro}"
            )
            raise

