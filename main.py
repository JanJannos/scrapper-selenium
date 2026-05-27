import argparse
from pathlib import Path

from paginated_scraper import PaginatedScraper
from sites_config import load_sites


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a configured site scraper.")
    parser.add_argument(
        "site",
        nargs="?",
        default="quotes",
        help="Site key from the config file (default: quotes)",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).parent / "sites.json",
        help="Path to sites JSON config",
    )
    args = parser.parse_args()

    sites = load_sites(args.config)
    if args.site not in sites:
        available = ", ".join(sorted(sites))
        raise SystemExit(f"Unknown site {args.site!r}. Available: {available}")

    with PaginatedScraper() as scraper:
        results = scraper.scrape(sites[args.site])

    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)

    output_path = results_dir / f"{args.site}.txt"
    output_path.write_text("\n---\n".join(results) + ("\n" if results else ""))

    print(f"Wrote {len(results)} items to {output_path}")


if __name__ == "__main__":
    main()
