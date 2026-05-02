import cv2


class VideoCamera(object):
    def __init__(self):
        # Open the laptop camera
        self.video = cv2.VideoCapture(0)

    def __del__(self):
        self.video.release()

    def get_frame(self):
        success, image = self.video.read()
        if not success:
            return None

        # Optional: Flip image horizontally if it looks like a mirror
        image = cv2.flip(image, 1)

        # Encode the frame into JPEG format
        ret, jpeg = cv2.imencode('.jpg', image)
        return jpeg.tobytes()