import reflex as rx
import os

config = rx.Config(
    app_name="app",
    # api_url="ws://backend-svc:8001",
    backend_url=os.getenv("BACKEND_URL", "http://backend-svc:8001"),
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)
