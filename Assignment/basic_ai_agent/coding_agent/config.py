import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

WORKING_DIR = Path(__file__).parent.parent

TIMEOUT_CMD = 30


