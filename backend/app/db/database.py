"""
数据库连接配置
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import settings
from pathlib import Path

# 获取绝对路径的数据库URL
if "sqlite" in settings.DATABASE_URL:
    # 将相对路径转换为绝对路径
    db_url = settings.DATABASE_URL
    if db_url.startswith("sqlite:///./"):
        # 相对路径：./qe_helper.db -> 转为绝对路径
        db_path = db_url.replace("sqlite:///./", "")
        base_dir = Path(__file__).parent.parent.parent  # 从 app/db/database.py 到 backend/
        db_path = str((base_dir / db_path).resolve())
        db_url = f"sqlite:///{db_path}"
    elif db_url.startswith("sqlite:///"):
        # 已经是绝对路径或相对路径
        db_path = db_url.replace("sqlite:///", "")
        if not Path(db_path).is_absolute():
            base_dir = Path(__file__).parent.parent.parent
            db_path = str((base_dir / db_path).resolve())
            db_url = f"sqlite:///{db_path}"
    
    print(f"数据库路径: {db_url}")  # 调试信息
    
    engine = create_engine(
        db_url,
        connect_args={"check_same_thread": False, "timeout": 20},
        pool_pre_ping=True,  # 连接前ping，确保连接有效
        echo=False
    )
else:
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,  # 连接前ping，确保连接有效
        echo=False
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """获取数据库会话"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

