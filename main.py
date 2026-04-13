from mymodel import InteriorDesignModel
import time
import subprocess

def main():
    print("=" * 50)
    print("🏠 AI INTERIOR ROOM DESIGN GENERATOR 🏠")
    print("=" * 50)
    print()
    
    model = InteriorDesignModel()
    print()
    
    print("Step 1: Choose your design")
    print("-" * 40)
    
    print("Room Types:")
    print("  1. Bedroom")
    print("  2. Living Room")
    print("  3. Hall")
    print("  4. Kitchen")
    
    room_input = input("\nEnter room type (number OR name): ").lower().strip()
    
    # Accept both numbers AND words
    room_map = {
        "1": "bedroom", "bedroom": "bedroom",
        "2": "living room", "living room": "living room", "living": "living room",
        "3": "hall", "hall": "hall",
        "4": "kitchen", "kitchen": "kitchen"
    }
    room_type = room_map.get(room_input, "bedroom")
    
    print("\nStyles:")
    print("  1. Modern")
    print("  2. Vintage")
    print("  3. Minimalist")
    print("  4. Luxury")
    
    style_input = input("\nEnter style (number OR name): ").lower().strip()
    
    style_map = {
        "1": "modern", "modern": "modern",
        "2": "vintage", "vintage": "vintage",
        "3": "minimalist", "minimalist": "minimalist",
        "4": "luxury", "luxury": "luxury"
    }
    style = style_map.get(style_input, "modern")
    
    print()
    print(f"\n✅ Creating: {style} {room_type}")
    print()
    
    print("Step 2: AI is generating...")
    start_time = time.time()
    
    image = model.generate_room(room_type, style)
    
    end_time = time.time()
    
    filename = f"{style}_{room_type}_{int(time.time())}.png"
    model.save_image(image, filename)
    
    print()
    print("=" * 50)
    print("✅ GENERATION COMPLETE! ✅")
    print("=" * 50)
    print(f"📁 Image: {filename}")
    print(f"⏱️  Time: {round(end_time - start_time, 2)} seconds")
    print()
    
    print("🎨 Opening your image...")
    subprocess.run(["open", filename])
    
    with open("results_output.txt", "w") as f:
        f.write(f"AI Interior Design Generator Results\n")
        f.write(f"=" * 40 + "\n")
        f.write(f"Room Type: {room_type}\n")
        f.write(f"Style: {style}\n")
        f.write(f"Image: {filename}\n")
        f.write(f"Status: Success ✅\n")

if __name__ == "__main__":
    main()