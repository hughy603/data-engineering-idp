from dagster import ScheduleDefinition, define_asset_job
from .assets import daily_metric

# Define a job that materializes the daily_metric asset
daily_job = define_asset_job("daily_metric_job", selection=[daily_metric])

# Define a schedule that runs the job every day at midnight
daily_schedule = ScheduleDefinition(
    job=daily_job,
    cron_schedule="0 0 * * *",
)
