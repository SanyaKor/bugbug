from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory

SERVICES_DIR = Path(__file__).resolve().parents[1] / "services"


def check_alembic_heads(service: str) -> None:
    config = Config(str(SERVICES_DIR / service / "alembic.ini"))
    heads = ScriptDirectory.from_config(config).get_heads()

    if len(heads) != 1:
        raise SystemExit(
            f"{service}: expected one Alembic head, found {heads}. "
            "Check the down_revision of your migration against the base branch."
        )


if __name__ == "__main__":
    services = (
        "hackbot-api",
        # "reviewhelper-api",
    )

    for service in services:
        check_alembic_heads(service)
