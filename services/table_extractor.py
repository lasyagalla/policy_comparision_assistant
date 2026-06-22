import pdfplumber
import pandas as pd


def extract_tables(pdf_file):

    tables_list = []

    pdf_file.seek(0)

    with pdfplumber.open(pdf_file) as pdf:

        for page_number, page in enumerate(pdf.pages):

            tables = page.extract_tables()

            for table in tables:

                if table:

                    df = pd.DataFrame(
                        table[1:],
                        columns=table[0]
                    )

                    tables_list.append(
                        {
                            "page": page_number + 1,
                            "table": df
                        }
                    )

    return tables_list