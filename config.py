import os
from dotenv import load_dotenv
load_dotenv()

def env_required(key):
    value = os.getenv(key, "").strip()
    if not value:
        raise RuntimeError(f"Set {key} in Render Environment")
    return value

BOT_TOKEN = env_required("BOT_TOKEN")
MONGO_URI = env_required("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "elitenumstore")
ADMIN_IDS = {int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip().isdigit()}
UPI_ID = os.getenv("UPI_ID", "adityamani355-1@oksbi").strip()
UPI_NAME = os.getenv("UPI_NAME", "Aditya Mani")
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "").strip().lstrip("@")
MIN_RECHARGE = float(os.getenv("MIN_RECHARGE", "50"))
MAX_RECHARGE = float(os.getenv("MAX_RECHARGE", "50000"))
REFERRAL_BONUS = float(os.getenv("REFERRAL_BONUS", "10"))
