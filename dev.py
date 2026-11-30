"""Development entry point: run the API with auto-reload.

Use ``python dev.py`` from the terminal or press F5 in an IDE (Visual Studio,
PyCharm, VS Code) with this file as the startup script — the same convenience
as ``dotnet run``. The app is passed to uvicorn as an import string because
``--reload`` requires it, and ``app_dir`` keeps the ``src`` layout working
without an editable install.

Set ``DEV_RELOAD=0`` to disable file watching: auto-reload restarts the server
process, which can detach an IDE debugger, so it is handy to turn it off when
you need breakpoints inside a running request.
"""

import os

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "booking_api.main:app",
        app_dir="src",
        host="127.0.0.1",
        port=8000,
        reload=os.getenv("DEV_RELOAD", "1") not in {"0", "false", "False"},
    )
