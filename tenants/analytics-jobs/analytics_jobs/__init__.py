from dagster import Definitions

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
        "data_platform": DataPlatformResource(
            conn_string="postgresql://localhost:5432/mydb", username="admin"
        )
    },
    schedules=[basic_schedule, partition_schedule],
)
