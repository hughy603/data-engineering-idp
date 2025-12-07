from dagster import (
    ScheduleDefinition,
    build_schedule_from_partitioned_job,
    define_asset_job,
)
from .assets import daily_metric, my_first_asset

# 1. Basic Cron Schedule Example
# Define a job for a non-partitioned asset
basic_job = define_asset_job("basic_example_job", selection=[my_first_asset])

# Run every day at 9:00 AM
basic_schedule = ScheduleDefinition(
    job=basic_job,
    cron_schedule="0 9 * * *",
)

# 2. Partition Schedule Example
# Define a job for the partitioned asset
daily_metric_job = define_asset_job("daily_metric_job", selection=[daily_metric])

# Automatically creates a schedule based on the partitions_def of the job's assets
partition_schedule = build_schedule_from_partitioned_job(
    job=daily_metric_job,
)
