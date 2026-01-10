import os
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor


# Get a tracer instance (typically used for manual spans)
tracer = trace.get_tracer(__name__)



def create_span(name: str):
    """Decorator for creating manual spans around a function."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            with tracer.start_as_current_span(name) as span:
                try:
                    result = func(*args, **kwargs)
                    span.set_attribute("status", "success")
                    return result
                except Exception as e:
                    span.set_attribute("status", "error")
                    span.set_attribute("error", str(e))
                    raise
        return wrapper
    return decorator 

def setup_telemetry(app=None):
    """Configure OpenTelemetry tracing"""
    # Configuration
    service_name = os.getenv("OTEL_SERVICE_NAME", "backend-api")
    otlp_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://otel-collector:4318")
    
    resource = Resource.create({"service.name": service_name}) 
    provider = TracerProvider(resource=resource)
    
    exporter = OTLPSpanExporter(endpoint=f"{otlp_endpoint}/v1/traces")
    provider.add_span_processor(BatchSpanProcessor(exporter)) 
    
    trace.set_tracer_provider(provider)
    
    # Instrumenter FastAPI
    if app:
        FastAPIInstrumentor.instrument_app(app)
        print(f"OpenTelemetry: FastAPI instrumentation enabled for service '{service_name}'.")
    else:
        print("OpenTelemetry: FastAPI instrumentation skipped (no app instance provided).")

    return provider

