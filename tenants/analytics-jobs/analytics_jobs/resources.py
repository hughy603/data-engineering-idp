from dagster import ConfigurableResource


class DataPlatformResource(ConfigurableResource):
    """
    A dummy resource that simulates a connection to a data platform.
    """

    conn_string: str
    username: str

    def get_connection(self):
        """
        Simulates getting a connection.
        """
        return f"Connected to {self.conn_string} as {self.username}"
