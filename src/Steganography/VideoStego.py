import cv2

def invert_video_pixels(input_video_path, output_video_path):
    cap = cv2.VideoCapture(input_video_path)
    frame_width = int(cap.get(3))
    frame_height = int(cap.get(4))
    fps = int(cap.get(5))

    out = cv2.VideoWriter(output_video_path, cv2.VideoWriter_fourcc(*'XVID'), fps, (frame_width, frame_height))

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        inverted_frame = cv2.bitwise_not(frame)
        out.write(inverted_frame)

    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"Video pixels inverted and saved to {output_video_path}")

if __name__ == "__main__":
    input_video_path = "input.mp4"
    output_video_path = "output.mp4"

    invert_video_pixels(input_video_path, output_video_path)
