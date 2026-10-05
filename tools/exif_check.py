# quick EXIF dump for evidence photos
import sys
from PIL import Image
from PIL.ExifTags import TAGS
img = Image.open(sys.argv[1])
for k, v in (img._getexif() or {}).items():
    print(TAGS.get(k, k), v)
