"""
Models for Air Pollution Data

This module defines the data models used to represent and validate air pollution data. It includes models for individual air pollution records, statistical metrics, and aggregated statistics for countries and years.
"""

from typing import List, Optional
from pydantic import BaseModel, Field

class AirPollutionModel(BaseModel):
    """Represents a single record of air pollution data with various attributes. This is based on croissant scheme"""
    entity: str = Field(None, title="Entity", description="Global entity, e.g., a country or continent")
    code: Optional[str] = Field(None, title="Code", description="Country-specific code")
    year: int = Field(None, title="Year", description="Year ranging from 1750 to 2022")
    nitrogen_oxide_nox: float = Field(None, title="Nitrogen oxide (NOx)")
    sulphur_dioxide_so2: float = Field(None, title="Sulphur dioxide (SO₂) emissions")
    carbon_monoxide_co: float = Field(None, title="Carbon monoxide (CO) emissions")
    organic_carbon_oc: float = Field(None, title="Organic carbon (OC) emissions")
    non_methane_volatile_organic_compounds_nmvoc: float = Field(None, title="Non-methane volatile organic compounds (NMVOC) emissions")
    black_carbon_bc: float = Field(None, title="Black carbon (BC) emissions")
    ammonia_nh3: float = Field(None, title="Ammonia (NH₃) emissions")


def get_metric_codes() -> list:
    """Returns a list of metric codes used in the `AirPollutionModel` for statistical calculations."""
    return ['nitrogen_oxide_nox','sulphur_dioxide_so2','carbon_monoxide_co','organic_carbon_oc',
            'non_methane_volatile_organic_compounds_nmvoc','black_carbon_bc','ammonia_nh3']


class Statistic(BaseModel):
    """Represents statistical metrics for a particular air pollution metric.

    Attributes:
    - name (str): Name of the metric.
    - average (float): Average value of the metric.
    - median (float): Median value of the metric.
    - std (float): Standard deviation of the metric.
    """
    name: str
    average: float
    median: float
    std: float


class CountryStatistics(BaseModel):
    """Aggregates statistics for a particular country.

    Attributes:
    - entity (str): Name of the entity (country).
    - code (str): Country-specific code.
    - statistics (List[Statistic]): List of statistical metrics for the country.
    """
    entity: str
    code: str
    statistics: List[Statistic]


class CountriesStatistics(BaseModel):
    """Contains aggregated statistics for multiple countries.

    Attributes:
    - countries (List[CountryStatistics]): List of `CountryStatistics` instances.
    """
    countries: List[CountryStatistics]


class YearStatistics(BaseModel):
    """Aggregates statistics for a particular year.

    Attributes:
    - year (int): The year of the statistics.
    - statistics (List[Statistic]): List of statistical metrics for the year.
    """
    year: int
    statistics: List[Statistic]


class YearsStatistics(BaseModel):
    """Contains aggregated statistics for multiple years.

    Attributes:
    - years (List[YearStatistics]): List of `YearStatistics` instances.
    """
    years: List[YearStatistics]
