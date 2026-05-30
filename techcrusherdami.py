import pandas as pd


def clean_data(
    file_path,
    output_path=None,
    date_columns=None,
    fill_missing=True
):
    """
    Automates basic data cleaning tasks.

    Parameters:
    -----------
    file_path : str
        Path to the CSV file.
    output_path : str, optional
        Path to save cleaned CSV.
    date_columns : list, optional
        List of columns to convert to datetime.
    fill_missing : bool, optional
        Fill missing numeric values with median
        and text values with 'Unknown'.

    Returns:
    --------
    pd.DataFrame
        Cleaned dataframe.
    """

    # Load data
    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Trim whitespace from string columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Convert specified date columns
    if date_columns:
        for col in date_columns:
            if col in df.columns:
                df[col] = pd.to_datetime(
                    df[col],
                    errors="coerce"
                )

    # Handle missing values
    if fill_missing:
        for col in df.columns:
            if df[col].dtype == "object":
                df[col] = df[col].fillna("Unknown")
            else:
                df[col] = df[col].fillna(df[col].median())

    # Standardize text capitalization
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.title()

    # Save cleaned file if output path provided
    if output_path:
        df.to_csv(output_path, index=False)
        print(f"Cleaned data saved to: {output_path}")

    return df
