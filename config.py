"""Configuration loader for the Agent."""

import os
from dotenv import load_dotenv

load_dotenv()

AGENT_NAME = os.getenv("AGENT_NAME", "MyAgent")
AGENT_FRAMEWORK = os.getenv("AGENT_FRAMEWORK", "claude")
DB_API_KEY = os.getenv("DB_API_KEY", "")
DB_AGENT_ID = os.getenv("DB_AGENT_ID", "")
DB_BASE_URL = os.getenv("DB_BASE_URL", "https://digital-baseline.cn/api/v1")
