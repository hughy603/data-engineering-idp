from dagster import AssetExecutionContext, asset, Definitions

@asset
def my_first_asset(context: AssetExecutionContext):
    """
    Hello world asset.
    """
    context.log.info("Hello from the Data Engineering IDP!")
    return [1, 2, 3]

defs = Definitions(
    assets=[my_first_asset],
)
