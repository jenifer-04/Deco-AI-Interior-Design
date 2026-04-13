from flask import Flask, render_template, request, send_file
from mymodel import InteriorDesignModel
import os
import time
import random

app = Flask(__name__)
model = InteriorDesignModel()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    room_type = request.form.get('room_type')
    style = request.form.get('style')
    
    print(f"🎨 Generating: {style} {room_type}")
    
    # Generate the image
    image = model.generate_room(room_type, style)
    
    # Save with unique filename
    filename = f"static/generated_{style}_{room_type}_{int(time.time())}_{random.randint(1,10)}.png"
    os.makedirs('static', exist_ok=True)
    model.save_image(image, filename)
    
    return {'image_url': filename, 'room_type': room_type, 'style': style}

if __name__ == '__main__':
    app.run(debug=True, port=8010)