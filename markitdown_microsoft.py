from markitdown import MarkItDown

# documento = r"C:\__projetos_programacao__\_concurso_dockling\2025\CESPE_CEBRASPE_2025_TRT_10ª_REGIÃO_(DF_e_TO)_Analista_Judiciário_Área_Apoio_Especializado_Especialidade_Tecnologia_da_Informação\cespe-cebraspe-2025.pdf"
documento = r"C:\__projetos_programacao__\_concurso_dockling\2025\CESPE_CEBRASPE_2025_TRT_10ª_REGIÃO_(DF_e_TO)_Analista_Judiciário_Área_Apoio_Especializado_Especialidade_Tecnologia_da_Informação\trt_10_regiao_df_e_.pdf"
md = MarkItDown() # Set to True to enable plugins
result = md.convert(documento)
with open("m_output.md", "w", encoding="utf-8") as f:
    f.write(result.markdown)
print('pronto')