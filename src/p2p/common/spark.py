"""Shared Spark session helper. Scripts and tests call get_spark(); nobody builds their own."""

import os
from pathlib import Path

from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession

WINDOWS_HADOOP_HOME = r"C:\hadoop\hadoop-3.3.6"

def _ensure_hadoop_home_on_windows() -> None:
    """On Windows, point HADOOP_HOME at winutils if the terminal did not set it."""
    if os.name != "nt":
        return
    if not os.environ.get("HADOOP_HOME"):
        os.environ["HADOOP_HOME"] = WINDOWS_HADOOP_HOME
    bin_dir = str(Path(os.environ["HADOOP_HOME"]) / "bin")
    if bin_dir not in os.environ.get("PATH", ""):
        os.environ["PATH"] = bin_dir + os.pathsep + os.environ.get("PATH", "")

def get_spark(app_name: str = "p2p", shuffle_partitions: int = 4) -> SparkSession:
    _ensure_hadoop_home_on_windows()

    builder = (
        SparkSession.builder.appName(app_name)
                    .master("local[2]")  ##Runs Spark on this machine with 2 core threads.
                    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") #Part 1 of 2: Enable Delta Lake SQL extensions
                    .config("spark.sql.shuffle.partitions", str(shuffle_partitions)) #Part 2 of 2: Set the number of shuffle partitions to 4 (default is 200)
                    .config(
                        "spark.sql.catalog.spark_catalog",
                        "org.apache.spark.sql.delta.catalog.DeltaCatalog",
                    )
                    .config("spark.ui.enabled", "false")  # Disable the Spark UI for tests to avoid port conflicts
        )
    return configure_spark_with_delta_pip(builder).getOrCreate() #Adds the Delta Lake package to Spark and returns a SparkSession object
    