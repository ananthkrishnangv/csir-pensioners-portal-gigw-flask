
import os
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-in-prod")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///portal.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024
    STORAGE_ROOT = os.getenv("STORAGE_ROOT", os.path.abspath("storage"))
    JWT_ISSUER = "csir-portal"
    JWT_AUDIENCE = "csir-users"
    JWT_EXP_MINUTES = 60
    LAB_NAME = "CSIR-SERC Chennai"
    DEFAULT_LANG = os.getenv("DEFAULT_LANG", "en")
    SUPPORTED_LANGS = ["en","hi","ta"]
