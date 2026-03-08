from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String)
    status_code = Column(Integer)
    https = Column(Boolean)
    content_security_policy = Column(Boolean)
    x_frame_options = Column(Boolean)
    x_xss_protection = Column(Boolean)