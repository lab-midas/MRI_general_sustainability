### 🛠️ Global Configuration Dictionaries #######################################
# This section provides:
# - Dictionaries for configuring x-axis, y-axis, and hue options for all plots.
# - Functions to generate time-based groupings (Hour, Day, Week, Month, Year)
#   for x-axis.
# - Layout settings for Plotly visualizations (tick angles, category order, etc.).
# - Utility functions to prepare DataFrames for plotting with standardized
#   column names and labels.

from turtle import pd

from duckdb import pl

from global_utils import *


### 📅 X-Axis Configuration & Layout ###########################################
# This section defines:
# - Dictionaries and functions for configuring time-based x-axis groupings
#   (Hour, Day, Weekday, Week, Month, Year).
# - Layout settings for Plotly plots, including tick angles, category order, and slider visibility.
# - Utilities to generate sorted category arrays for weeks and months.


def X_AXIS_CONFIGS(df: pl.DataFrame, agg_column="Date_energy") -> Dict:
    """
    Returns a configuration dictionary for x-axis time groupings in plots. The
    agg_column parameter specifies the column to use for date aggregation.

    This function provides a nested dictionary with settings for different time periods
    (Hour, Day, Weekday, Week, Month, Year), each supporting two modes:
    - Aggregated across all dates (e.g., all Mondays or all Januaries combined)
    - Not aggregated (e.g., each specific date, week, or month shown separately)

    For each time period and aggregation mode, the configuration includes:
        - 'expression': Polars expression to compute the x-axis values from the date column
        - 'target_column': Name of the column to store the computed x-axis values
        - 'layout': Plotly layout settings (tick angle, type, category order, etc.)
        - 'title_add': Suffix for axis titles

    Structure:
        {
            <Time Period>: {
                <Aggregation Mode>: {
                    'expression': ...,
                    'target_column': ...,
                    'layout': ...,
                    'title_add': ...
                }
            }
        }

    Parameters:
        df (pl.DataFrame): DataFrame containing a date column (default: 'Date_energy').
        agg_column (str): Name of the date column to use for aggregation and x-axis calculations. (default: 'Date_energy')

    Returns:
        Dict: Nested dictionary with configuration for each time period and aggregation mode,
              including expressions, target column names, and Plotly layout settings.
    """

    def week_categoryarray(df: pl.DataFrame, agg_column: str) -> list[str]:
        """
        Returns a sorted list of year-week strings ("YYYY-WW") for the x-axis.
        Due to the construction the list is sorted by year and week number.

        Parameters:
            df (pl.DataFrame): DataFrame containing the date column specified by agg_column.
            agg_column (str): Name of the date column to use for extracting year and week information

        Returns:
                list[str]: A list of strings in the format "YYYY-WW" representing each week in the data,
                           sorted by year and week number.
        """
        # Generate a list of years
        years = range(
            df[agg_column].dt.year().min(),
            df[agg_column].dt.year().max() + 1,
        )
        # Get the maximum year to determine how many weeks to include for the last year
        max_year = df[agg_column].dt.year().max()

        # Generate a list of year-week strings for each year and week number
        return [
            f"{year}-{week:02d}"
            for year in years
            for week in range(
                0,
                (
                    df.filter(df[agg_column].dt.year() == year)[agg_column]
                    .dt.week()
                    .max()
                    if year == max_year
                    else 53
                )
                + 1,
            )
        ]

    def month_categoryarray(df: pl.DataFrame, agg_column: str) -> list[str]:
        """
        Returns a sorted list of year-month strings ("YYYY-MM") for the x-axis.
        The list is sorted by year and month.

        Parameters:
            df (pl.DataFrame): DataFrame containing the date column specified by agg_column.
            agg_column (str): Name of the date column to use for extracting year and month information

        Returns:
            list[str]: A list of strings in the format "YYYY-MM" representing each month in the data,
                       sorted by year and month.
        """
        # Generate a list of years
        years = range(
            df[agg_column].dt.year().min(),
            df[agg_column].dt.year().max() + 1,
        )
        # Get the maximum year to determine how many months to include for the last year
        max_year = df[agg_column].dt.year().max()
        # Generate a list of year-month strings for each year and month number,
        # ensuring that for the last year only months up to the maximum month in the data are included
        return [
            f"{year}-{month:02d}"
            for year in years
            for month in range(1, 13)
            if not (
                year == max_year
                and month
                > df.filter(df[agg_column].dt.year() == year)[agg_column]
                .dt.month()
                .max()
            )
        ]

    # Generate the configuration dictionary for x-axis time groupings based on the
    # provided DataFrame and aggregation column.
    return {
        "Hour": {
            False: {
                "expression": df[agg_column].dt.strftime("%Y-%m-%d %H"),
                "target_column": "Hour",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="date",
                    title="Hour",
                ),
                "title_add": "Hour",
            },
            True: {
                "expression": df[agg_column].dt.strftime("%H"),
                "target_column": "Hour",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    title="Hour of Day",
                    categoryorder="array",
                    categoryarray=list(range(0, 24)),
                ),
                "title_add": "Hour",
            },
        },
        "Day": {
            False: {
                "expression": df[agg_column].dt.strftime("%Y-%m-%d"),
                "target_column": "Day",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="date",
                    title="Day",
                ),
                "title_add": "Day",
            },
            True: {
                "expression": df[agg_column].dt.strftime("%d"),
                "target_column": "Day",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Day",
                    categoryorder="category ascending",
                    categoryarray=list(range(1, 32)),
                ),
                "title_add": "Day",
            },
        },
        "Weekday": {
            False: {
                "expression": df[agg_column].dt.strftime("%A"),
                "target_column": "WeekDay",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    categoryorder="array",
                    categoryarray=WEEKDAY_ORDER,
                    type="category",
                    title="Weekday",
                ),
                "title_add": "Weekday",
            },
            True: {
                "expression": df[agg_column].dt.strftime("%A"),
                "target_column": "WeekDay",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    categoryorder="array",
                    categoryarray=WEEKDAY_ORDER,
                    type="category",
                    title="Weekday",
                ),
                "title_add": "Weekday",
            },
        },
        "Week": {
            False: {
                "expression": df[agg_column].dt.strftime("%Y-%W"),
                "target_column": "YearWeek",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Year-Week",
                    categoryorder="array",
                    categoryarray=week_categoryarray(df, agg_column),
                    dtick=3,
                ),
                "title_add": "Week",
            },
            True: {
                "expression": df[agg_column].dt.strftime("%W"),
                "target_column": "Week",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Week",
                    categoryorder="category ascending",
                    categoryarray=list(range(0, 54)),
                ),
                "title_add": "Week",
            },
        },
        "Month": {
            False: {
                "expression": df[agg_column].dt.strftime("%Y-%m"),
                "target_column": "Month",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Year-Month",
                    categoryorder="array",
                    categoryarray=month_categoryarray(df, agg_column),
                ),
                "title_add": "Month",
            },
            True: {
                "expression": df[agg_column].dt.strftime("%m"),
                "target_column": "Month",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Month",
                    categoryorder="category ascending",
                    categoryarray=list(range(1, 13)),
                ),
                "title_add": "Month",
            },
        },
        "Year": {
            False: {
                "expression": df[agg_column].dt.strftime("%Y"),
                "target_column": "Year",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Year",
                ),
                "title_add": "Year",
            },
            True: {
                "expression": df[agg_column].dt.strftime("%Y"),
                "target_column": "Year",
                "layout": dict(
                    tickangle=45,
                    rangeslider=dict(visible=False),
                    type="category",
                    title="Year",
                ),
                "title_add": "Year",
            },
        },
    }


### 📈 Y-Axis Configuration #####################################################
# This section defines global Y-axis configurations for different measurements
# and examinations.
# - Each configuration includes:
#   - target_column: The column in the DataFrame to use for the y-axis values
#   - title: The title for the y-axis in the plot
#   - agg_column: Optional column for aggregation (e.g., date or time)
# - Used to standardize y-axis options across all dashboard plots.
Y_AXIS_CONFIGS = {
    "Measurements Count": {
        "target_column": "MeasurementID_meas",
        "title": "Number of Measurements",
        "agg_column": None,
    },
    "Examinations Count": {
        "target_column": "ExaminationID_exam",
        "title": "Number of Examinations",
        "agg_column": None,
    },
    "Examination Energy": {
        "target_column": "TotalEnergy_KWh_exam",
        "title": "Energy per Examination",
        "agg_column": "ExaminationStart_exam",
    },
    "Measurement Energy": {
        "target_column": "TotalEnergy_KWh_meas",
        "title": "Energy per Measurement",
        "agg_column": "MeasurementStart_meas",
    },
    "Data Entries": {
        "target_column": "Data Entries",
        "title": "Number of Data Entries",
        "agg_column": None,
    },
    "Contrast Agent": {
        "target_column": "Contrast Agent",
        "title": "Number of applied Contrast Agents",
        "agg_column": None,
    },
    "Measurement Time": {
        "target_column": "ScanDuration_s_meas",
        "title": "Measurement Time",
        "agg_column": None,
    },
    "Examination Time": {
        "target_column": "ScanDuration_s_exam",
        "title": "Examination Time",
        "agg_column": None,
    },
    "Occupancy Measurement Time": {
        "target_column": "ScanDuration_s_meas",
        "title": "Occupancy Measurement Time",
        "agg_column": None,
    },
    "Occupancy Examination Time": {
        "target_column": "ScanDuration_s_exam",
        "title": "Occupancy Examination Time",
        "agg_column": None,
    },
}

### 🎨 Hue Configuration #######################################################
# This section defines global hue configurations for grouping variables in plots.
# - Each configuration includes:
#   - target_column: The column in the DataFrame to use for the hue values
#   - title: The title for the hue in the plot
# - Used to standardize grouping and color encoding across dashboard visualizations.
HUE_CONFIGS = {
    "MRI Machine": {"target_column": "Machine_scan", "title": "MRI Scanner"},
    "Department": {"target_column": "Department", "title": "Department"},
}


### 📅 Month Order  ###########################################################
MONTH_ORDER = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

### 📅 WeekDay Order ###########################################################
WEEKDAY_ORDER = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


### 🎨 Color List ##############################################################
COLOR_LIST = [
    "red",
    "blue",
    "green",
    "orange",
    "magenta",
    "brown",
    "grey",
]

### 🗂️ DataFrame Plotting Configuration #######################################
# Utility function to prepare a DataFrame for plotting:
# - Adds or transforms columns for x-axis, y-axis, and hue based on user selections.
# - Maps selection names to standardized DataFrame columns and labels.
# - Returns the transformed DataFrame and relevant column names for plotting.


def get_configs(
    df: pl.DataFrame,
    x_select: str = None,
    y_select: str = None,
    hue_select: str = None,
    agg_across_dates: bool = None,
    avg_across_dates: bool = None,
) -> tuple[pl.DataFrame, str, str, str, str]:
    """
    Prepare a DataFrame for plotting by adding appropriate x, y, and hue columns.

    This function creates new temporal columns (Day, Week, Month, etc.) and maps user-friendly
    selection names to the corresponding DataFrame column names for plotting.

    Parameters:
        df (pl.DataFrame): DataFrame containing date and measurement information.
        x_select (str): Time period for the x-axis ('Day', 'WeekDay',
                        'Week', 'Month', or 'Year').
        y_select (str): Data type for the y-axis ('Measurements', 'Examinations
                        'Data Entries', etc.).
        hue_select (str): Grouping variable ('MRI Machine').
        agg_across_dates (bool): If True, aggregates across all years (e.g., all
                                    Januaries together).
        avg_across_dates (bool): If True, uses daily averages instead of raw counts.

    Returns:
        tuple[pl.DataFrame, str, str, str, str]: Tuple containing:
            - Transformed DataFrame with new columns for x, y, and hue.
            - x-axis column name (str)
            - y-axis column name (str)
            - hue column name (str)
            - y-axis label (str)
            - hue label (str)

    """
    # Ensuse if agg_across_dates is a boolean or None
    if not isinstance(agg_across_dates, bool) and agg_across_dates is not None:
        raise ValueError("agg_across_dates must be a boolean value.")

    # Ensure if avg_across_dates is a boolean or None
    if not isinstance(avg_across_dates, bool) and avg_across_dates is not None:
        raise ValueError("avg_across_dates must be a boolean value.")

    # Handle y_select
    if y_select is not None:

        # Check if y_select is valid
        if y_select not in Y_AXIS_CONFIGS:
            valid_options = list(Y_AXIS_CONFIGS.keys())
            raise ValueError(
                f"y_select must be one of {valid_options}, got '{y_select}'"
            )
        y_value = Y_AXIS_CONFIGS[y_select]["target_column"]
        y_title = Y_AXIS_CONFIGS[y_select]["title"]
        agg_column = Y_AXIS_CONFIGS[y_select]["agg_column"]
    else:
        y_value, y_title, agg_column = None, None, None

    # Handle x_select
    if x_select is not None:

        # If agg_column is specified, use it to get the x-axis configurations
        if agg_column:
            x_configs = X_AXIS_CONFIGS(df, agg_column=agg_column)
        # Otherwise, use the default date column 'Date_day_general'
        else:
            x_configs = X_AXIS_CONFIGS(df)

        # Check if x_select is valid
        if x_select not in x_configs:
            valid_options = list(x_configs.keys())
            raise ValueError(
                f"x_select must be one of {valid_options}, got '{x_select}'"
            )

        # Select configuration based on agg_across_dates
        config = x_configs[x_select][int(agg_across_dates)]
        if config["target_column"] not in df.columns:
            df = df.with_columns(config["expression"].alias(config["target_column"]))
        x_value = config["target_column"]
        title_add = config["title_add"]
    else:
        x_value = None
        title_add = None

    # Handle hue_select
    if hue_select is not None:

        # Check if hue_select is valid
        if hue_select not in HUE_CONFIGS:
            valid_options = list(HUE_CONFIGS.keys())
            raise ValueError(
                f"hue_select must be one of {valid_options}, got '{hue_select}'"
            )
        hue_value = HUE_CONFIGS[hue_select]["target_column"]
        hue_title = HUE_CONFIGS[hue_select]["title"]
    else:
        hue_value = None
        hue_title = None

    return (df, x_value, y_value, hue_value, y_title, hue_title, title_add)
