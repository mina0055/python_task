from PIL import Image

def edit_image(input_path, output_path):
    # Load the image using Pillow
    img = Image.open(input_path)
    
    
    img = img.convert("RGB")
    
    # Get image dimensions
    width, height = img.size
    
    # Load pixel data
    pixels = img.load()
    
    for x in range(width // 4):
        for y in range(height):
            pixels[x, y] = (0, 0, 0)
    
    # Save the modified image
    img.save(output_path)
    print(f"Modified image saved to {output_path}")

input_image_path =  r"E:\new python\strawberry.jpg"
output_image_path = r"E:\new python\output.jpg"

edit_image(input_image_path, output_image_path)
