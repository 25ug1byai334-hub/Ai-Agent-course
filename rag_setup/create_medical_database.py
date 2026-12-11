
"""
Convert medical.csv into formatted text documents for a RAG database.
Each disease becomes an individual text document.
"""

import pandas as pd
from pathlib import Path


def create_medical_text_database(csv_path: str, output_path: str):

    # Read CSV
    df = pd.read_csv(csv_path)

    # Remove unwanted index column
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]

    # Normalize column names
    df.columns = df.columns.str.strip()

    documents = []

    for index, row in df.iterrows():

        disease = row.get("disease", "Unknown Disease")

        document_text = f"""
Disease: {disease}

Overview:
{row.get('Overview', 'Not available')}

Symptoms:
{row.get('Symptoms', 'Not available')}

When to see a doctor:
{row.get('When to see a doctor', 'Not available')}

Causes:
{row.get('Causes', 'Not available')}

Risk Factors:
{row.get('Risk factors', 'Not available')}

Complications:
{row.get('Complications', 'Not available')}

Prevention:
{row.get('Prevention', 'Not available')}

Diagnosis:
{row.get('Diagnosis', 'Not available')}

Treatment:
{row.get('Treatment', 'Not available')}

Lifestyle and Home Remedies:
{row.get('Lifestyle and home remedies', 'Not available')}

Coping and Support:
{row.get('Coping and support', 'Not available')}

This document provides medical information about {disease}.
"""

        documents.append(document_text.strip())

    # Write documents
    with open(output_path, "w", encoding="utf-8") as f:

        for i, doc in enumerate(documents):

            f.write(doc)

            if i < len(documents) - 1:
                f.write("\n\n---\n\n")

    print(f"Successfully created {output_path}")
    print(f"Converted {len(documents)} diseases from {csv_path}")

    return len(documents)


if __name__ == "__main__":

    script_dir = Path(__file__).parent

    csv_path = script_dir.parent / "data" / "medical.csv"

    output_path = (
        script_dir.parent / "data" / "medical_database.txt"
    )

    num_diseases = create_medical_text_database(
        str(csv_path),
        str(output_path)
    )

    print(f"\nOutput file location: {output_path}")
    print(f"Total diseases processed: {num_diseases}")
