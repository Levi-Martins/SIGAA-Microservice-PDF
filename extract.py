import pdfplumber
import pandas as pd
from typing import BinaryIO


def processar_pdf(pdf_file: BinaryIO):
    tabelas = []

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if len(table) < 2:
                    continue

                raw_columns = table[0]
                clean_columns = []
                none_count = 0
                for col in raw_columns:
                    if col is None or col.strip() == "":
                        clean_columns.append(f"None_{none_count}")
                        none_count += 1
                    else:
                        clean_columns.append(col.strip())

                df = pd.DataFrame(table[1:], columns=clean_columns)
                tabelas.append(df)

    dados_json = []

    for df in tabelas:
        for _, row in df.iterrows():
            registro = {}
            for col in df.columns:
                valor = row[col]
                registro[col] = valor.strip() if isinstance(valor, str) else valor
            dados_json.append(registro)

    # Processa os dados para extrair disciplinas e resumo
    disciplinas = []
    resumo_carga_horaria = {}

    i = 0
    while i < len(dados_json):
        item = dados_json[i]

        # Disciplinas
        if item.get("None_0") and item.get("CH") and item.get("Nota") and item.get("Situação"):
            disciplina = {
                "periodo": item.get("Ano/Período\nLetivo"),
                "codigo": item.get("None_0"),
                "nome": item.get("None_1"),
                "ch": item.get("CH"),
                "turma": item.get("Turma"),
                "frequencia": item.get("Freq %"),
                "nota": item.get("Nota"),
                "situacao": item.get("Situação"),
            }
            disciplinas.append(disciplina)

        # Resumo carga horária
        elif item.get("None_0") and isinstance(item.get("None_0"), str) and "Carga Horária" in item.get("None_0"):
            nome_ch = item["None_0"]
            resumo_carga_horaria[nome_ch] = {
                "exigido": item.get("Exigido"),
                "integralizado": item.get("Integralizado"),
                "computavel": item.get("Computável"),
                "pendente": item.get("Pendente"),
            }

        i += 1

    return {
        "disciplinas": disciplinas,
        "resumo_carga_horaria": resumo_carga_horaria,
    }
