import json
from pathlib import Path

from paginated_scraper import SiteConfig


def load_sites(config_path: Path) -> dict[str, SiteConfig]:
    data = json.loads(config_path.read_text())
    return {name: SiteConfig.from_dict(name, site) for name, site in data.items()}
