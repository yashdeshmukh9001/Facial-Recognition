import face_recognition

def recognize_faces_in_frame(frame, known_encodings, known_names):
    rgb_frame = frame[:, :, ::-1]  # Convert BGR to RGB

    face_locations = face_recognition.face_locations(rgb_frame)
   
