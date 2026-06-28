import pandas as pd
def transform_data(df_gd)
    def prepare_data(df_gd):
        # Carregar lista de OS prioritárias
        df_FOCO_PERDAS = pd.read_excel(r'C:\Users\addr\ATTs\priority_orders.xlsx')

        # Garantir que OS seja string
        df_gd['OS'] = df_gd['OS'].astype(str)
        df_FOCO_PERDAS['OS'] = df_FOCO_PERDAS['OS'].astype(str)
        filtroFOCO = df_FOCO_PERDAS['OS'].tolist()

        # Converter ABERTURA para datetime e aplicar filtros
        df_gd['ABERTURA'] = pd.to_datetime(df_gd['ABERTURA'])
        df_gd = df_gd[df_gd['ABERTURA'].dt.year >= 2025]
        df_gd = df_gd[df_gd['ABERTURA'] >= pd.Timestamp('2025-10-01')]

        return df_gd, filtroFOCO


    def apply_business_rules(data_gd):
        GD_filtrado = data_gd.copy()

        # Exclusão
        filtro_exclusao = ["alt", "elevad"]
        mascara_exclusao = GD_filtrado['OBSERVACAO_ABERTURA'].str.contains('|'.join(filtro_exclusao), case=False, na=False)
        GD_filtrado = GD_filtrado[~mascara_exclusao].copy()

        # Defeitos
        filtro_defeitos = ["girando", "travad", "defeito"]
        mascara_defeitos = GD_filtrado['OBSERVACAO_ABERTURA'].str.contains('|'.join(filtro_defeitos), case=False, na=False)
        GD_filtrado.loc[mascara_defeitos, ['DIRECAO', 'PRIORIDADE']] = ['DIRECIONADA', 'Prioridade 1']

        # Direcionadas
        prioridades_direcionadas = ['Prioridade 0', 'Prioridade 1', 'Prioridade 2']
        GD_filtrado.loc[GD_filtrado['PRIORIDADE'].isin(prioridades_direcionadas), 'DIRECAO'] = 'DIRECIONADA'

        # Decola
        filtro_decola = ["rtc", "rtp"]
        mascara_decola = GD_filtrado["OBSERVACAO_ABERTURA"].str.lower().str.contains('|'.join(filtro_decola), na=False)
        GD_filtrado.loc[mascara_decola, ['ESPECIAL', 'PRIORIDADE', 'DIRECAO']] = ['DECOLA', 'Prioridade 0', 'DIRECIONADA']

        # Isca
        filtro_isca = ["isca", "suspeita de ligacao fora de faturamento"]
        mascara_isca = GD_filtrado['OBSERVACAO_ABERTURA'].str.lower().str.contains('|'.join(filtro_isca), na=False)
        GD_filtrado.loc[mascara_isca, ['ESPECIAL', 'DIRECAO']] = ['ISCA', 'DIRECIONADA']

        # Provisórias
        filtro_provisorias = ["provisorias"]
        mascara_provisorias = GD_filtrado['OBSERVACAO_ABERTURA'].str.lower().str.contains('|'.join(filtro_provisorias), na=False)
        GD_filtrado.loc[mascara_provisorias, ['ESPECIAL', 'DIRECAO']] = ['PROVISORIAS', 'DIRECIONADA']

        return GD_filtrado


    def casos_especificos(data_gd, filtroFOCO):
        GD_filtrado = data_gd.copy()

        # Clientes específicos
        filtroGD_P0 = [2109072, 864606, 1075988]
        GD_filtrado.loc[(GD_filtrado['CODIGO_CLIENTE'].isin(filtroGD_P0)) &
                        (GD_filtrado['TIPO NOTA'] == 'FISCALIZACAO'), 'PRIORIDADE'] = 'Prioridade 0'

        # FOCO_PERDAS
        mascara_FOCO = GD_filtrado['OS'].isin(filtroFOCO)
        GD_filtrado.loc[mascara_FOCO, 'ESPECIAL'] = 'FOCO_PERDAS'

        # Contagem de placas
        filtroGD = ["contagem de placas", "contar placas", "verificar quantidade"]
        mascara_contaplaca = GD_filtrado['OBSERVACAO_ABERTURA'].str.lower().str.contains('|'.join(filtroGD), na=False)
        GD_filtrado.loc[mascara_contaplaca, 'ESPECIAL'] = 'GD A REVELIA - PROGRAMAR'

        # Pulso
        filtro_pulso = ["pulso"]
        mascara_pulso = GD_filtrado['OBSERVACAO_ABERTURA'].str.lower().str.contains('|'.join(filtro_pulso), na=False)
        GD_filtrado.loc[mascara_pulso, 'ESPECIAL'] = 'PERDA PULSO'

        # Prospec
        filtro_prospec = ["prospec"]
        mascara_prospec = GD_filtrado['OBSERVACAO_ABERTURA'].str.lower().str.contains('|'.join(filtro_prospec), na=False)
        GD_filtrado.loc[mascara_prospec, ['ESPECIAL', 'PRIORIDADE', 'DIRECAO']] = ['PROSPEC', 'Prioridade 0', 'DIRECIONADA']

        # Remover duplicados
        GD_filtrado.drop_duplicates(subset=['TIPO_SERVICO', 'LOGRADOURO'], inplace=True)

        return GD_filtrado


    print("Dados tratados com sucesso!")
    return df_gd