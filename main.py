from docling.document_converter import DocumentConverter
import os
from datetime import datetime
from docling_core.types.doc.base import ImageRefMode

root = os.path.dirname(os.path.abspath(__file__))
print(root)



inicio = datetime.now()
print(inicio.strftime("%Y-%m-%d %H:%M:%S"))
print(f"Inicio: {inicio}")
source = r"2025\CESPE_CEBRASPE_2025_TRT_10ª_REGIÃO_(DF_e_TO)_Analista_Judiciário_Área_Apoio_Especializado_Especialidade_Tecnologia_da_Informação\cespe-cebraspe-2025.pdf"  
converter = DocumentConverter()
result = converter.convert(source)
# with open("PROVA.md", "w", encoding="utf-8") as f:
#     f.write(result.document.export_to_markdown(
#         file_name="PROVA.md",
#         image_mode=ImageRefMode.REFERENCED))
result.document.save_as_markdown(
    filename="PROVA.md",
    image_mode=ImageRefMode.REFERENCED,
)
fim = datetime.now()
print(f"Fim: {fim.strftime("%Y-%m-%d %H:%M:%S")}")
print(f"Tempo total: {fim - inicio}")

# import pymupdf

# prova = pymupdf.open("2025\CESPE_CEBRASPE_2025_TRT_10ª_REGIÃO_(DF_e_TO)_Analista_Judiciário_Área_Apoio_Especializado_Especialidade_Tecnologia_da_Informação\cespe-cebraspe-2025.pdf")
# inicio = False
# for i, pagina in enumerate(prova):
#     texto = pagina.get_text()
#     if 'CONHECIMENTOS ESPECÍFICOS' in texto:
#         inicio = True
#     if inicio:
#         print(f"Página {i+1}:")
#         print(texto)
#         print("-="*50)
#         print("\n")
