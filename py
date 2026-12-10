import json
from pathlib import Path


def process_items(items: list[dict]) -> list[str]:
  """Filters active items and formats their names."""
  return [
      item["name"].strip().title()
      for item in items
      if item.get("active", False) and "name" in item
  ]


def main() -> None:
  # Sample data (could also be loaded from a file or API)
  sample_data = [
      {"name": "  alice smith ", "active": True},
      {"name": "bob jones", "active": False},
      {"name": "charlie brown", "active": True},
  ]

  try:
    results = process_items(sample_data)
    print(f"Found {len(results)} active users:")
    for user in results:
      print(f" - {user}")

    # Optional: Save output to a JSON file
    output_file = Path("output.json")
    output_file.write_text(json.dumps(results, indent=2), encoding="utf-8")

  except Exception as e:
    print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
  main()
