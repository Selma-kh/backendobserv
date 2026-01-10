# metrics.py
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
from opentelemetry import metrics

# Exporter vers le Collector OTLP via HTTP
exporter = OTLPMetricExporter(endpoint="http://otel-collector:4318/v1/metrics")

reader = PeriodicExportingMetricReader(exporter)
provider = MeterProvider(metric_readers=[reader])
metrics.set_meter_provider(provider)

# Créer des métriques
meter = metrics.get_meter("mon-app")
requests_counter = meter.create_counter(
    "http_requests_total", description="Nombre total de requêtes"
)
