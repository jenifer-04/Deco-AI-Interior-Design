from PIL import Image
import os

class InteriorDesignModel:
    def __init__(self):
        print("✅ AI Interior Design Generator Ready!")
        print("📸 Using REAL room photographs")
        
        self.image_folder = "static/images"
        
        # Map all 16 combinations to real photos
        self.image_map = {
            # Bedrooms
            ("bedroom", "modern"): f"{self.image_folder}/modern_bedroom.png",
            ("bedroom", "vintage"): f"{self.image_folder}/vintage_bedroom.png",
            ("bedroom", "minimalist"): f"{self.image_folder}/minimalist_bedroom.png",
            ("bedroom", "luxury"): f"{self.image_folder}/luxury_bedroom.png",
            
            # Living Rooms
            ("living room", "modern"): f"{self.image_folder}/modern_living_room.png",
            ("living room", "vintage"): f"{self.image_folder}/vintage_living_room.png",
            ("living room", "minimalist"): f"{self.image_folder}/minimalist_living_room.png",
            ("living room", "luxury"): f"{self.image_folder}/luxury_living_room.png",
            
            # Kitchens
            ("kitchen", "modern"): f"{self.image_folder}/modern_kitchen.png",
            ("kitchen", "vintage"): f"{self.image_folder}/vintage_kitchen.png",
            ("kitchen", "minimalist"): f"{self.image_folder}/minimalist_kitchen.png",
            ("kitchen", "luxury"): f"{self.image_folder}/luxury_kitchen.png",
            
            # Halls
            ("hall", "modern"): f"{self.image_folder}/modern_hall.png",
            ("hall", "vintage"): f"{self.image_folder}/vintage_hall.png",
            ("hall", "minimalist"): f"{self.image_folder}/minimalist_hall.png",
            ("hall", "luxury"): f"{self.image_folder}/luxury_hall.png",
        }
    
    def generate_room(self, room_type, style):
        """Get the room image for the selected combination"""
        
        print(f"📸 Loading {style} {room_type}...")
        
        key = (room_type, style)
        image_path = self.image_map.get(key)
        
        if image_path and os.path.exists(image_path):
            image = Image.open(image_path)
            print(f"✅ Loaded: {style} {room_type}")
            return image
        else:
            print(f"❌ Image not found: {image_path}")
            # Create a fallback image
            from PIL import ImageDraw
            img = Image.new('RGB', (512, 512), (100, 150, 200))
            draw = ImageDraw.Draw(img)
            draw.text((150, 250), f"{style.upper()} {room_type.upper()}", fill=(255,255,255))
            return img
    
    def save_image(self, image, filename="generated_room.png"):
        """Save the generated image"""
        image.save(filename)
        print(f"📁 Saved: {filename}")
        return filename