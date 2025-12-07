from dagster import Definitions, EnvVar

from .assets import (
    my_first_asset,
    my_second_asset,
    raw_data,
    transformed_data,
    daily_metric,
)
from .resources import DataPlatformResource
from .schedules import basic_schedule, partition_schedule


defs = Definitions(
    assets=[my_first_asset, my_second_asset, raw_data, transformed_data, daily_metric],
    resources={
        "source_db": DataPlatformResource(
            conn_string=EnvVar("SOURCE_DB_CONN_STRING"),
            username=EnvVar("SOURCE_DB_USERNAME"),
        )
    },
    schedules=[basic_schedule, partition_schedule],
)
