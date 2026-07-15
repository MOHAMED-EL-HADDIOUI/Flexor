"""OpenTelemetry Tracing — Distributed tracing for request tracking."""
import logging
from contextlib import contextmanager

logger = logging.getLogger(__name__)


def setup_tracing(service_name: str = "flexor", endpoint: str | None = None):
    """Setup OpenTelemetry tracing. Returns a no-op if opentelemetry is not installed."""
    try:
        from opentelemetry import trace
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import ConsoleSpanExporter

        provider = TracerProvider()
        if endpoint:
            try:
                from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
                exporter = OTLPSpanExporter(endpoint=endpoint)
                provider.add_span_processor(exporter)
            except ImportError:
                pass

        provider.add_span_processor(ConsoleSpanExporter())
        trace.set_tracer_provider(provider)
        return trace.get_tracer(service_name)
    except ImportError:
        logger.info("OpenTelemetry not installed, using no-op tracer")
        return NoOpTracer()


class NoOpTracer:
    def start_span(self, name, **kwargs):
        return NoOpSpan()

    @contextmanager
    def start_as_current_span(self, name, **kwargs):
        yield NoOpSpan()


class NoOpSpan:
    def set_attribute(self, key, value): pass
    def add_event(self, name, attributes=None): pass
    def __enter__(self): return self
    def __exit__(self, *args): pass
