"""
Main Entry Point for Air Pollution Data Pipeline

This script serves as the main entry point for the air pollution data pipeline, integrating the ETL (Extract, Transform, Load)
process and starting the FastAPI service to expose the processed data through an API.

The script performs the following:
1. **Run the ETL Process**:
   - Extracts, transforms, and validates air pollution data from a CSV file.
   - Stores the cleaned and validated data for further use by the API.
2. **Start the API**:
   - Launches the FastAPI web server to expose endpoints that provide air pollution statistics by country and year.


The script can be executed as a standalone program by running:
    ```
    python main.py
    ```

Notes:
- The ETL process must complete successfully before the API starts to ensure the data is validated and ready for querying.
- For larger datasets or production environments, the ETL could be scheduled separately and the API started after data is prepared.
"""

from src import etl
from src.api import start_api

def main() -> None:
    """
    Runs the ETL process and starts the FastAPI application. The ETL process is executed first to ensure the data is ready before starting the API.
    - It first calls `etl.main()` to execute the ETL pipeline.
    - Then, it starts the API by calling `start_api()` from `src.api`, launching a FastAPI web service for data access.
    """
    # Run ETL
    etl.main()

    # Start API
    start_api()

if __name__ == "__main__":
    main()
