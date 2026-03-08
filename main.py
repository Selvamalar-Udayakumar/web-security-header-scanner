from fastapi import FastAPI
from database import engine, SessionLocal
import models
from scanner import scan_website

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.get("/scan")
def scan(url: str):

    result = scan_website(url)

    db = SessionLocal()

    scan_data = models.ScanResult(
        url=result.get("url"),
        status_code=result.get("status_code"),
        https=result.get("https"),
        content_security_policy=result.get("content_security_policy"),
        x_frame_options=result.get("x_frame_options"),
        x_xss_protection=result.get("x_xss_protection")
    )

    db.add(scan_data)
    db.commit()

    return result