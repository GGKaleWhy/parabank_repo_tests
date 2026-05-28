import json
import os
from pathlib import Path

_ROOT = Path(__file__).parent.parent
_ENVS_DIR = Path(__file__).parent / "environments"


def load_config() -> dict:
    env = os.getenv("TEST_ENV", "local")
    config_file = _ENVS_DIR / f"{env}.json"
    if not config_file.exists():
        raise FileNotFoundError(f"Config not found: {config_file}")
    with config_file.open() as f:
        cfg = json.load(f)

    # allow env-var overrides for CI/CD
    overrides = {
        "base_url": "BASE_URL",
        "api_base_url": "API_BASE_URL",
        "browser": "BROWSER",
        "headless": "HEADLESS",
        "selenoid_url": "SELENOID_URL",
    }
    for key, env_var in overrides.items():
        val = os.getenv(env_var)
        if val is not None:
            if key == "headless":
                val = val.lower() in ("1", "true", "yes")
            cfg[key] = val

    return cfg


config = load_config()
