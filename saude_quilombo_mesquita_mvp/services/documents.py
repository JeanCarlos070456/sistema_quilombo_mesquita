import os
from datetime import datetime
from fpdf import FPDF

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def _safe_text(txt:str)->str:
    return (txt or '').strip()

def gerar_declaracao_residencia(nome:str, comunidade:str, referencia:str, coords, data:datetime) -> str:
    lat = coords[0] if coords else None
    lon = coords[1] if coords else None

    pdf = FPDF(); pdf.add_page(); pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font('Arial','B',16); pdf.cell(0,10,'DECLARACAO DE RESIDENCIA (SEM CEP)',ln=True,align='C')
    pdf.set_font('Arial','',12)
    pdf.multi_cell(0,8, f'Eu, {_safe_text(nome)}, residente na comunidade {_safe_text(comunidade)}, '
                     f'declaro para os devidos fins que resido no local descrito abaixo e que '
                     f'pode ser identificado por ponto de referencia e coordenadas geograficas.')
    pdf.ln(2); pdf.set_font('Arial','B',12); pdf.cell(0,8,'Dados:',ln=True); pdf.set_font('Arial','',12)
    pdf.cell(0,8,f'Nome: {_safe_text(nome)}',ln=True)
    pdf.cell(0,8,f'Comunidade: {_safe_text(comunidade)}',ln=True)
    pdf.multi_cell(0,8,f'Ponto de referencia: {_safe_text(referencia)}')
    if lat is not None and lon is not None:
        pdf.cell(0,8,f'Coordenadas: {lat:.6f}, {lon:.6f}',ln=True)
    else:
        pdf.cell(0,8,'Coordenadas: (nao informadas)',ln=True)
    pdf.ln(4); pdf.cell(0,8,f'Data: {data.strftime('%d/%m/%Y %H:%M')}',ln=True)
    pdf.ln(16); pdf.cell(0,8,'Assinatura do declarante: ________________________________',ln=True)
    out_dir = os.path.join(BASE_DIR,'data'); os.makedirs(out_dir, exist_ok=True)
    filename = f'declaracao_residencia_{data.strftime('%Y%m%d_%H%M%S')}.pdf'
    out_path = os.path.join(out_dir, filename); pdf.output(out_path); return out_path
