from google.cloud import storage

def list_files_in_bucket(bucket_name):
    # Create a client
    client = storage.Client()

    # Get the bucket
    bucket = client.bucket(bucket_name)

    # List files
    blobs = bucket.list_blobs()
    print(f"Files in bucket '{bucket_name}':")
    for blob in blobs:
        print(blob.name)

if __name__ == "__main__":
    bucket_name = "animelist1"  # 🔹 replace with your bucket name
    list_files_in_bucket(bucket_name)
