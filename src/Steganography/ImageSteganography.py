from PIL import Image

def change_pixel_color(image_path, output_path, target_hex_color):
    original_image = Image.open(image_path)
    width, height = original_image.size

    modified_image = Image.new("RGB", (width, height))

    for y in range(height):
        for x in range(width):
            pixel = original_image.getpixel((x, y))
            modified_pixel = (target_hex_color >> 16, (target_hex_color >> 8) & 0xFF, target_hex_color & 0xFF)
            modified_image.putpixel((x, y), modified_pixel)

    modified_image.save(output_path)
    print(f"Pixel color changed and saved to {output_path}")

def change_pixel_color(image_path, output_path, target_hex_color):
    original_image = Image.open(image_path)
    width, height = original_image.size

    modified_image = Image.new("RGB", (width, height))

    for y in range(height):
        for x in range(width):
            pixel = original_image.getpixel((x, y))
            modified_pixel = (target_hex_color >> 16, (target_hex_color >> 8) & 0xFF, target_hex_color & 0xFF)
            modified_image.putpixel((x, y), modified_pixel)

    modified_image.save(output_path)
    print(f"Pixel color changed and saved to {output_path}")

input_image_path = "../../data/image.jpg"

if __name__ == "__main__":

    output_image_path = "output.jpg"
    target_hex_color = 0xFF00FF  # Example: Hex color for magenta
change_pixel_color(input_image_path, output_image_path, target_hex_color)
input_image_path = "../../data/image.jpg"
output_image_path = "output.jpg"
target_hex_color = 0xFF0000  # Example: Hex color for magenta

change_pixel_color(input_image_path, output_image_path, target_hex_color)
