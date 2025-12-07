from dagster import asset, AssetExecutionContext, DailyPartitionsDefinition
from .resources import DataPlatformResource

daily_partitions = DailyPartitionsDefinition(start_date="2024-01-01")


@asset
def my_first_asset(context: AssetExecutionContext):
    """
    Hello world asset.
    """
    context.log.info("Hello from the Data Engineering IDP!")
    return [1, 2, 3]


@asset
def my_second_asset(context: AssetExecutionContext):
    """
    Hello world second asset.
    """
    context.log.info("Hello from the Data Engineering IDP!")
    return "hello"


@asset
def raw_data(context: AssetExecutionContext, data_platform: DataPlatformResource):
    """
    Ingests raw data using the data platform resource.
    """
    conn = data_platform.get_connection()
    context.log.info(f"Ingesting raw data using: {conn}")
    return {"data": [1, 2, 3, 4, 5], "source": "raw"}


@asset(deps=[raw_data])
def transformed_data(context: AssetExecutionContext):
    """
    Transforms the raw data.
    """
    context.log.info("Transforming data...")
    return [x * 2 for x in [1, 2, 3, 4, 5]]


@asset(partitions_def=daily_partitions)
def daily_metric(context: AssetExecutionContext):
    """
    Computes a daily metric for a specific partition.
    """
    partition_date = context.partition_key
    context.log.info(f"Computing metric for date: {partition_date}")
    return len(partition_date)
