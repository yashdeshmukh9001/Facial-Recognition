import cv2
import face_recognition

class VideoCamera:
    def __init__(self, known_face_encodings=[], known_face_names=[]):
        self.video = cv2.VideoCapture(0)
        self.known_face_encodings = known_face_encodings
        self.known_face_names = known_face_names

    def __del__(self):
        self.video.release()

    def update_known_faces(self, encodings, names):
        self.known_face_encodings = encodings
        self.known_face_names = names

    def get_frames(self):
        success, frame = self.video.read()
        if not success:
            return

        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)


        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
            name = "Unknown"

            if True in matches:
                match_index = matches.index(True)
                name = self.known_face_names[match_index]

            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        return b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n'
