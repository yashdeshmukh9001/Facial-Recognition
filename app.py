from flask import Flask, render_template, Response, request, redirect, url_for
import os
import cv2
import face_recognition
from camera import VideoCamera

app = Flask(__name__)
camera = None
known_face_encodings = []
known_face_names = []

UPLOAD_FOLDER = 'static'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def index():
    global known_face_encodings, known_face_names

    if request.method == 'POST':
        name = request.form['name']
        file = request.files['image']

        if file and name:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], 'uploaded_face.jpg')
            file.save(filepath)

            # Load with OpenCV in BGR (force 3 channels)
            image_bgr = cv2.imread(filepath, cv2.IMREAD_COLOR)

            if image_bgr is None:
                return redirect(url_for('index', message="Failed to read image."))

            # Convert to RGB
            image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

            # Debugging info
            print("Image dtype:", image_rgb.dtype)
            print("Image shape:", image_rgb.shape)

            if image_rgb.dtype != 'uint8' or len(image_rgb.shape) != 3 or image_rgb.shape[2] != 3:
                return redirect(url_for('index', message="Image is not 8bit RGB format."))

           

            try:
                
                
              

                face_encodings = face_recognition.face_encodings(image_rgb)

            except RuntimeError as e:
                return redirect(url_for('index', message=f"face_recognition error: {str(e)}"))

            if face_encodings:
                known_face_encodings.clear()
                known_face_names.clear()
                known_face_encodings.append(face_encodings[0])
                known_face_names.append(name)
                if camera:
                    camera.update_known_faces(known_face_encodings, known_face_names)
                return redirect(url_for('index', message="Face registered successfully!"))
            else:
                return redirect(url_for('index', message="No face found in the image."))

    message = request.args.get('message')
    return render_template('index.html', message=message)

@app.route('/video_feed')
def video_feed():
    global camera
    if not camera:
        camera = VideoCamera(known_face_encodings, known_face_names)
    return Response(camera.get_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
