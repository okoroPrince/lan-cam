# this is the main file for my lan camera application 
import requests 
import cv2 as cv

url_img = 'http://192.168.0.164:8080/shot.jpg'
url_vid = 'http://192.168.0.164:8080/video'

def frame_shot():
    try:
        response = requests.get(url_img, timeout = 1)
        response.raise_for_status()
        with open('test.jpg', 'wb') as file:
            file.write(response.content)
    except Exception as err:
        print(f"Error occured: {err}")

def vid_stream():
    capture = cv.VideoCapture(url_vid)
    if capture.isOpened():
        while True:
            ret, frame = capture.read()
            if ret:
                cv.imshow('window', frame)
                if cv.waitKey(1) & 0xFF == ord('q'):
                    break
            else:
                break
        capture.release()
        cv.destroyAllWindows()
    else:    
        print("The ip is not connecting")

if __name__ == "__main__":
    frame_shot()
    vid_stream()
    