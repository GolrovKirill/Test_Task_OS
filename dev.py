"""Development entry point: run the API with auto-reload.

Use ``python dev.py`` from the terminal or press F5 in an IDE (Visual Studio,
PyCharm, VS Code) with this file as the startup script — the same convenience
as ``dotnet run``. The app is passed to uvicorn as an import string because
``--reload`` requires it, and ``app_dir`` keeps the ``src`` layout works
without an editable install.
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "booking_api.main:app",
        app_dir="src",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
