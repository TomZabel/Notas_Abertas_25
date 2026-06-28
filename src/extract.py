from hdbcli import dbapi
import pandas as pd
import time

from pandas.core.interchange.dataframe_protocol import DataFrame


def extract_data():
    #Conecta ao SAP HANA , executa a query e retorna um DF

    conn =dbapi.connect(address='EndercoBanco', port ="...5", user='MyUser', password='MyPass')

    try:
        with open("sql/query.sql", "r", encoding="utf-8") as file:
            sql = file.read()

    finally:

        data_GD = pd.read_sql(sql, conn)
        conn.close()

    if len(data_GD) <1000:
        raise Exception("Erro ao atualizar GS.")
    else :
        print('Dados recuperados com sucesso.')

    return df_gd