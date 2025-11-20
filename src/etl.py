"""
ETL (Extract, Transform, Load) Process for Air Pollution Data

This script performs an ETL process to clean and validate air pollution data from a CSV file. The script performs the following steps:
1. **Extract**: Load the data from a CSV file into a pandas DataFrame.
2. **Transform**:
   - Rename columns by creating slugs from the original names.
   - Drop unnecessary columns and handle missing values.
3. **Validate**: Validate each row of data using the `AirPollutionModel`.
4. **Load**: Save the cleaned and validated data into a CSV file.

Note:
- This implementation is exemplary and uses `pandas` for data handling, which is well-suited for small to moderately sized datasets.
- For larger datasets or for improved scalability, this process could be adapted to use `Apache Spark`, which provides distributed data processing.
- Spark's DataFrame API is similar to `pandas`, making the transition relatively straightforward.
"""

import pandas as pd
from slugify import slugify
from pydantic import ValidationError
from models import AirPollutionModel
from pathlib import Path


def create_slug(text: str) -> str:
    """
    Creates a slug version of the input string, replacing certain characters, removing stopwords, and limiting the slug length.
    :param text: The text to be slugified.
    :return: A slug version of the input string.
    """
    return slugify(text,
            replacements=[["₃", "3"], ["₂", "2"]],
            stopwords=["emissions"],
            max_length=50,
            separator="_")


def describe_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Describes the basic statistics and missing values for the input DataFrame.
    :param df: The DataFrame to describe.
    :return: A DataFrame containing basic statistical descriptions and missing values counts.
    """
    des1 = df.describe(include='all')
    des2 = df.isnull().sum().to_frame(name='NA count').T
    des1 = pd.concat([des1, des2])
    return des1


def transform_data(df) -> pd.DataFrame:
    """
    Cleans and transforms the input DataFrame by:
        - Dropping unnecessary columns.
        - Renaming columns using slugs.
        - Replacing `NaN` values with `None` for string fields.
    :param df: The DataFrame to transform.
    :return: The transformed DataFrame.
    """

    # Drop empty last column due to extra comma in the end of rows
    df = df.iloc[:, :-1]

    # Rename columns using slugs
    df.columns = [create_slug(col) for col in df.columns]

    # Replace NaN values with None for string fields
    df = df.where(pd.notnull(df), None)

    return df


def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validates the DataFrame rows using the `AirPollutionModel` from Pydantic. Any validation errors are printed, and only valid data is returned.
    :param df: The DataFrame to validate.
    :return: A DataFrame containing only the valid rows.
    """
    valid_data = []
    for index, row in df.iterrows():
        try:
            validated_row = AirPollutionModel(**row.to_dict())
            valid_data.append(validated_row.dict())
        except ValidationError as e:
            print(f"Validation error at row {index}: {e}")
    return pd.DataFrame(valid_data)


def store_validated_data(df: pd.DataFrame, filename: Path) -> None:
    """
    Stores the validated DataFrame into a CSV file.
    :param df: The validated DataFrame to store.
    :param filename: The file path where the DataFrame will be saved.
    """
    df.to_csv(filename, index=False)


def main() -> None:
    """The main function orchestrates the ETL process by:
        1. Loading the air pollution CSV data.
        2. Performing transformation and basic descriptive analysis.
        3. Validating the data.
        4. Saving the cleaned and validated data to a new CSV file.
    Exceptions: The script catches any general exceptions during the ETL process and prints a relevant error message.
    This function will be executed if the script is run as a standalone program:
    `python etl.py`
    """
    try:
        data_path = Path(__file__).parent.parent / "data"

        # Extract from CSV
        df = pd.read_csv(data_path / "air-pollution.csv")

        # Transform
        df = transform_data(df)

        # Describe basic statistics and missing values (Optional)
        describe_data(df).to_csv(data_path / "air-pollution-stats.csv")

        # Validation
        validated_df = validate_data(df)

        # Store validated data
        store_validated_data(validated_df, (data_path / 'table.csv'))

        print("ETL finished!")

    except Exception as e:
        print(f"An error occurred on the ETL process. {e}")


if __name__ == "__main__":
    main()