"""List Cloud Storage buckets in a Google Cloud project."""
import argparse
from google.cloud import storage
from google.api_core.exceptions import GoogleAPICallError


def main():
    parser = argparse.ArgumentParser(description="List Google Cloud Storage buckets")
    parser.add_argument("project_id", help="Your Google Cloud project ID")
    args = parser.parse_args()

    try:
        buckets = list(storage.Client(project=args.project_id).list_buckets(project=args.project_id))
    except GoogleAPICallError as error:
        parser.exit(1, f"Google Cloud request failed: {error}\n")

    if not buckets:
        print("No Cloud Storage buckets found in this project.")
        return
    for bucket in buckets:
        print(f"{bucket.name}  ({bucket.location})")


if __name__ == "__main__":
    main()
