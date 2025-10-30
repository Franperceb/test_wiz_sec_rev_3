from fastapi import FastAPI

# OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)

# Set up OpenTelemetry
# 1. Set a resource to identify our service
resource = Resource(attributes={
    "service.name": "my-fastapi-service"
})

# 2. Set up a TracerProvider
trace.set_tracer_provider(TracerProvider(resource=resource))

# 3. Use a ConsoleSpanExporter to print spans to the console
# In a production environment, you would use an OTLP exporter to send data to a backend.
span_processor = SimpleSpanProcessor(ConsoleSpanExporter())
trace.get_tracer_provider().add_span_processor(span_processor)

# Create a FastAPI application instance
app = FastAPI()

# 4. Apply the FastAPI instrumentation to the app
FastAPIInstrumentor.instrument_app(app)


# Define a simple root endpoint
@app.get("/")
async def read_root():
    """A simple endpoint that returns a welcome message."""
    return {"message": "Hello, World"}


# Define another example endpoint with a path parameter
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    """An endpoint to demonstrate path parameters and query strings."""
    return {"item_id": item_id, "q": q}

# To run this application:
# 1. Install necessary packages:
#    pip install fastapi uvicorn opentelemetry-api opentelemetry-sdk opentelemetry-instrumentation-fastapi
# 2. Save the code as a Python file (e.g., main.py).
# 3. Run with uvicorn:
#    uvicorn main:app --reload
#
# When you access http://127.0.0.1:8000/ or http://127.0.0.1:8000/items/5
# you will see trace information printed to your console.