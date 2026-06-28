from src.extract import extract_data
from src.transform import transform_data
from src.load import export_excel


def main():
    df = extract_data()

    df = transform_data(df)

    export_excel(df)


if __name__ == "__main__":
    main()