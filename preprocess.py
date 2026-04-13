cat > preprocess.py << 'EOF'
from PIL import Image

def resize_image(image_path, size=(512,512)):
    img = Image.open(image_path)
    img = img.resize(size)
    img.save(image_path)
    return True

def optimize_image(image_path):
    img = Image.open(image_path)
    img.save(image_path, optimize=True)
    return True

print("Preprocess module ready")
EOF

echo "✅ preprocess.py created"