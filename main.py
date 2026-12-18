"""Convenience entry point for running the API from the repository root."""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "build_rest_api.main:app",
        app_dir="src",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
