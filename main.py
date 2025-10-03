import cv2
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print('Error: Could not open webcam')
    exit()
while True:
    #capture frame by frame
    ret, frame = cap.read()
    if not ret:
        print('Error: Failed To capture image')
        break
    #convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    #detect faces in the gray scale image
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    #draw rectangle around faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
    #display count of faces
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame, f"People Count: {len(faces)}", (10, 30), font, 1, (255, 0, 0), 2, cv2.LINE_AA)
    #display frame with face directions and people count
    cv2.imshow("facetracking and counting", frame)
    #exit the loop when the "q" key is pressed
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break
#realease the webcam and close window
cap.release()
cv2.destroyAllWindows()
    
        