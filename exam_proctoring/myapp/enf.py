import sys
import cv2
import face_recognition
import pickle

def enf(fn):

    print("[INFO] quantifying faces...")
    imagePaths = fn
    try:
        data = pickle.loads(open(r'faces.pickles', "rb").read())

        knownEncodings = data["encodings"]
        knownNames = data["names"]
    except:
        # initialize the list of known encodings and known names
        knownEncodings = []
        knownNames = []

    # loop over the image paths
    for (i, imagePath) in enumerate(imagePaths):
        print(i,imagePath)
        # extract the person name from the image path
        print("[INFO] processing image {}/{}".format(i + 1,
            len(imagePaths)))
        print("imagepath-------",imagePath)
        name = imagePath[0]
        print("id=",name)
        # load the input image and convert it from RGB (OpenCV ordering)
        # to dlib ordering (RGB)

        image = cv2.imread(imagePath[1])
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # detect the (x, y)-coordnates of the bounding boxes
        # corresponding to each face in the input image
        boxes = face_recognition.face_locations(rgb,
            model='hog')

        # compute the facial embedding for the face
        encodings = face_recognition.face_encodings(rgb, boxes)

        # loop over the encodings
        for encoding in encodings:
            # add each encoding + name to our set of known names and
            # encodings
            knownEncodings.append(encoding)
            knownNames.append(name)

    # dump the facial encodings + names to disk
    print("[INFO] serializing encodings...")
    data = {"encodings": knownEncodings, "names": knownNames}
    f = open('faces.pickles', "wb")
    f.write(pickle.dumps(data))
    f.close()
if __name__ == "__main__":
    student_id = sys.argv[1]
    image_path = sys.argv[2]
    print([student_id, image_path])
    enf([[student_id,image_path]])