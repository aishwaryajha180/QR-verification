import cv2

class FaceVerifier:
    def compare_faces(self, saved_face_path: str, live_face_path: str) -> bool:
        """
        Dummy face comparison using image shape.
        For real usage, consider dlib or face_recognition libraries.
        """
        saved_image = cv2.imread(saved_face_path)
        live_image = cv2.imread(live_face_path)
        return saved_image is not None and live_image is not None and saved_image.shape == live_image.shape
