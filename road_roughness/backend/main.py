"""Start the backend:  python main.py   (settings in .env)"""
import uvicorn

from app.api import app
from app.config import APP_VERSION, HOST, PORT, SERVE_FRONTEND, FRONTEND_DIR

if __name__ == "__main__":
    SHOW = "127.0.0.1" if HOST == "0.0.0.0" else HOST
    print(f"\n  Road Roughness Platform backend {APP_VERSION}"
          f"\n  API:      http://{SHOW}:{PORT}/api/config"
          f"\n  API docs: http://{SHOW}:{PORT}/docs", flush=True)
    if SERVE_FRONTEND and FRONTEND_DIR.is_dir():
        print(f"  Web page: http://{SHOW}:{PORT}/   (frontend folder served too)", flush=True)
    print(flush=True)
    uvicorn.run(app, host=HOST, port=PORT)

