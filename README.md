# Google Cloud Storage bucket viewer

A small Python script that lists the Cloud Storage buckets and locations in a Google Cloud project. It reads bucket metadata; it does not change or upload files.

## Run

1. Install Python 3 and the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install).
2. Run `python -m pip install google-cloud-storage`.
3. Sign in with `gcloud auth application-default login`.
4. Ensure your account can view Cloud Storage buckets in your project (for example, with the Storage Viewer role).
5. Run `python list_buckets.py YOUR_PROJECT_ID`.

Do not commit credentials or service-account key files. This is a learning example; run it in your own GCP account before describing it as hands-on experience.
