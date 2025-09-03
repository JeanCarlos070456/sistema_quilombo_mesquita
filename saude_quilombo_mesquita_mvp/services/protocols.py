from .db import salvar_protocolo

def registrar_protocolo(tipo:str, numero:str, unidade:str, data:str, usuario:str, detalhes:str) -> int:
    return salvar_protocolo(tipo=tipo, numero=numero, unidade=unidade, data=data, usuario=usuario, detalhes=detalhes)
