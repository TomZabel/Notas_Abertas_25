def export_excel(df: pd.DataFrame) -> None:
    """
    Exporta o DataFrame tratado para Excel.
    """

    caminho_saida = "data/output/Sheet1.xlsx"

    df.to_excel(caminho_saida, index=False)

    print(f"Arquivo salvo com sucesso em: {caminho_saida}")