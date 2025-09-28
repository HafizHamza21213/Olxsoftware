from PIL import Image, ImageDraw, ImageFont
import os

def create_icon():
    """Create a simple icon for the application"""
    # Create a 64x64 icon
    size = 64
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a simple marketing icon
    # Background circle
    draw.ellipse([4, 4, size-4, size-4], fill=(52, 152, 219, 255), outline=(41, 128, 185, 255), width=2)
    
    # Draw "OLX" text
    try:
        # Try to use a default font
        font = ImageFont.load_default()
    except:
        font = None
    
    # Draw simple text representation
    draw.text((20, 20), "OLX", fill=(255, 255, 255, 255), font=font)
    
    # Save as ICO file
    img.save('icon.ico', format='ICO', sizes=[(64, 64), (32, 32), (16, 16)])
    print("Icon created successfully!")

if __name__ == "__main__":
    create_icon()