import os
import tempfile
import shutil
from django.conf import settings
from django.core.files.uploadedfile import InMemoryUploadedFile, TemporaryUploadedFile
from django.core.files.storage import FileSystemStorage
from io import BytesIO

# Setup Django settings
settings.configure(
    DEBUG=True,
    MEDIA_ROOT=tempfile.mkdtemp(),
    FILE_UPLOAD_TEMP_DIR=tempfile.mkdtemp(),
    FILE_UPLOAD_MAX_MEMORY_SIZE=2621440,  # Default 2.5MB
    FILE_UPLOAD_PERMISSIONS=None,  # Default is None
)

# Create a temporary directory for our test
test_dir = tempfile.mkdtemp()
print(f"Test directory: {test_dir}")

# Create a storage instance
storage = FileSystemStorage(location=test_dir)

# Test with InMemoryUploadedFile (small file)
small_content = b"Small file content"
small_file = InMemoryUploadedFile(
    file=BytesIO(small_content),
    field_name='small_file',
    name='small_file.txt',
    content_type='text/plain',
    size=len(small_content),
    charset=None,
    content_type_extra=None
)

# Save the small file
small_file_name = storage.save('small_file.txt', small_file)
small_file_path = os.path.join(test_dir, small_file_name)
print(f"Small file saved to: {small_file_path}")
print(f"Small file permissions: {oct(os.stat(small_file_path).st_mode)}")

# Test with TemporaryUploadedFile (large file)
large_content = b"Large file content" * 1000  # Make it larger than a typical chunk
temp_file = TemporaryUploadedFile(
    name='large_file.txt',
    content_type='text/plain',
    size=len(large_content),
    charset=None
)
temp_file.write(large_content)
temp_file.seek(0)

# Save the large file
large_file_name = storage.save('large_file.txt', temp_file)
large_file_path = os.path.join(test_dir, large_file_name)
print(f"Large file saved to: {large_file_path}")
print(f"Large file permissions: {oct(os.stat(large_file_path).st_mode)}")

# Clean up
temp_file.close()
shutil.rmtree(test_dir)
shutil.rmtree(settings.MEDIA_ROOT)
shutil.rmtree(settings.FILE_UPLOAD_TEMP_DIR)