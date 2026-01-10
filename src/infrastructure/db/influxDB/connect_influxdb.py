from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.exceptions import InfluxDBError
from influxdb_client.client.write_api import SYNCHRONOUS
from core.config.settings import settings
from time import sleep


def influx_write_sample_data():
    client = InfluxDBClient(
        url=settings.INFLUXDB_URL,
        token=settings.INFLUXDB_TOKEN,
        org=settings.INFLUXDB_ORG,
    )

    try:
        if client.ping():
            print("✅ InfluxDB connected successfully.")
        else:
            print("⚠️ InfluxDB ping failed.")
            return
    except InfluxDBError as e:
        print("❌ InfluxDB connection error:", e)
        return

    write_api = client.write_api(write_options=SYNCHRONOUS)

    for value in range(5):
        point = (
            Point("measurement1").tag("tagname1", "tagvalue1").field("field1", value)
        )
        try:
            write_api.write(
                bucket=settings.INFLUXDB_BUCKET, org=settings.INFLUXDB_ORG, record=point
            )
            print(f"✅ Wrote point: {value}")
        except Exception as e:
            print(f"❌ Error writing point {value}: {e}")
        sleep(1)

    # Optional: log all bucket names
    try:
        buckets = client.buckets_api().find_buckets().buckets
        print("📦 Existing buckets:", [b.name for b in buckets])
    except Exception as e:
        print("❌ Failed to list buckets:", e)
