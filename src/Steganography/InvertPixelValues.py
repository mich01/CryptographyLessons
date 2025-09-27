from PIL import Image

def invert_image_pixels(image_path, output_path):
    original_image = Image.open(image_path)
    inverted_image = Image.new("RGB", original_image.size)

    width, height = original_image.size
    for y in range(height):
        for x in range(width):
            pixel = original_image.getpixel((x, y))
            inverted_pixel = tuple(255 - value for value in pixel)
            inverted_image.putpixel((x, y), inverted_pixel)

    inverted_image.save(output_path)
    print(f"Image pixels inverted and saved to {output_path}")

if __name__ == "__main__":
    input_image_path = "../../data/image.jpg"
    output_image_path = "output.jpg"

    invert_image_pixels(input_image_path, output_image_path)
