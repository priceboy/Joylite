from storages.backends.s3 import S3Storage
from django.conf import settings


class SupabasePublicMediaStorage(S3Storage):
    bucket_name = settings.SUPABASE_STORAGE_BUCKET
    location = ""
    default_acl = None
    file_overwrite = False
    querystring_auth = False
    custom_domain = f"{settings.SUPABASE_URL}/storage/v1/object/public/{settings.SUPABASE_STORAGE_BUCKET}".replace("https://", "").replace("http://", "")
