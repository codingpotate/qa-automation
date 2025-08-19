from __future__ import annotations
from pydantic import BaseModel
import yaml
import os

class AppConfig(BaseModel):
    base_url: str = "https://www.saucedemo.com/"
    default_user: str = "standard_user"
    default_password: str = "secret_sauce"

def load_config() -> AppConfig:
    path = os.getenv("CONFIG_FILE", "config.yaml")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
    else:
        data = {}
    return AppConfig(**data)

CONFIG = load_config()
