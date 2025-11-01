"""
配置文件
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 数据库配置
    # 使用绝对路径，确保FastAPI和Celery Worker访问同一个数据库
    DATABASE_URL: str = "sqlite:///./qe_helper.db"
    
    @property
    def absolute_database_url(self) -> str:
        """返回绝对路径的数据库URL"""
        from pathlib import Path
        if self.DATABASE_URL.startswith("sqlite:///"):
            # 将相对路径转换为绝对路径
            db_path = self.DATABASE_URL.replace("sqlite:///", "")
            if not Path(db_path).is_absolute():
                # 相对于backend目录
                base_dir = Path(__file__).parent.parent  # 从 app/config.py 到 backend/
                db_path = str((base_dir / db_path).resolve())
            return f"sqlite:///{db_path}"
        return self.DATABASE_URL
    
    # Redis配置（用于Celery）
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    
    # 文件上传配置
    UPLOAD_DIR: str = "./uploads"
    OUTPUT_DIR: str = "./outputs"
    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB
    
    # 日志配置
    LOG_DIR: str = "./logs"
    LOG_LEVEL: str = "INFO"
    
    # API配置
    API_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
