import face_recognition

from keras.models import model_from_json
from keras.preprocessing import image
from keras.preprocessing.image import ImageDataGenerator

import numpy as np

import face_recognition
import argparse
import pickle
import cv2


def rec_face_image(imagepath):


   detected_name=[]
   idddss=imagepath.split('/')


   ap = argparse.ArgumentParser()

   data = pickle.loads(open(r'faces.pickles', "rb").read())

   # load the input image and convert it from BGR to RGB
   image = cv2.imread(imagepath)
   #print(image)
   h,w,ch=image.shape

   rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

   # detect the (x, y)-coordinates of the bounding boxes corresponding
   # to each face in the input image, then compute the facial embeddings
   # for each face

   boxes = face_recognition.face_locations(rgb,
      model='hog',)
   encodings = face_recognition.face_encodings(rgb, boxes)

   # initialize the list of names for each face detected
   names = []

   # loop over the facial embeddings
   for encoding in encodings:
      # attempt to match each face in the input image to our known
      # encodings
      matches = face_recognition.compare_faces(data["encodings"],
         encoding,tolerance=0.55)
      name = "Unknown"
      print (matches)

      # check to see if we have found a match
      if True in matches:
         # find the indexes of all matched faces then initialize a
         # dictionary to count the total number of times each face
         # was matched
         matchedIdxs = [i for (i, b) in enumerate(matches) if b]
         counts = {}

         # loop over the matched indexes and maintain a count for
         # each recognized face face
         for i in matchedIdxs:

            name = data["names"][i]
            counts[name] = counts.get(name, 0) + 1
            print(name,"================")
            if name not in detected_name:
               detected_name.append(name)
         print(counts, " rount ")
         # determine the recognized face with the largest number of
         # votes (note: in the event of an unlikely tie Python will
         # select first entry in the dictionary)
         name = max(counts, key=counts.get)
         print("result1111111", name)
   return detected_name

def camclick(img):
    try:
        model = model_from_json(
            open(r"C:\Users\shrey\OneDrive\Attachments\Desktop\main_proj\exam_proctoring\model\facial_expression_model_structure.json",
                 "r").read())
        model.load_weights(
            r'C:\Users\shrey\OneDrive\Attachments\Desktop\main_proj\exam_proctoring\model\facial_expression_model_weights.h5')  # load weights

        face_cascade = cv2.CascadeClassifier(
            r'C:\Users\shrey\OneDrive\Attachments\Desktop\main_proj\exam_proctoring\model\haarcascade_frontalface_default.xml')

        emotions = ('angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral')

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        #print(faces) #locations of detected faces
        emotion=None

        for (x,y,w,h) in faces:
            cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2) #draw rectangle to main image

            detected_face = img[int(y):int(y+h), int(x):int(x+w)] #crop detected face

            detected_face = cv2.cvtColor(detected_face, cv2.COLOR_BGR2GRAY) #transform to gray scale
            detected_face = cv2.resize(detected_face, (48, 48)) #resize to 48x48

            img_pixels = image.img_to_array(detected_face)
            img_pixels = np.expand_dims(img_pixels, axis = 0)

            img_pixels /= 255 #pixels are in scale of [0, 255]. normalize all pixels in scale of [0, 1]

            predictions = model.predict(img_pixels) #store probabilities of 7 expressions

            #find max indexed array 0: angry, 1:disgust, 2:fear, 3:happy, 4:sad, 5:surprise, 6:neutral
            max_index = np.argmax(predictions[0])

            emotion = emotions[max_index]

            return (emotion)

        return "neutral"
    except:

        return "neutral"




def rec_face_image(imagepath):


   detected_name=[]
   idddss=imagepath.split('/')


   ap = argparse.ArgumentParser()

   data = pickle.loads(open(r'C:\Users\shrey\OneDrive\Attachments\Desktop\main_proj\exam_proctoring\faces.pickles', "rb").read())

   # load the input image and convert it from BGR to RGB
   image = cv2.imread(imagepath)
   #print(image)
   h,w,ch=image.shape

   rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

   # detect the (x, y)-coordinates of the bounding boxes corresponding
   # to each face in the input image, then compute the facial embeddings
   # for each face

   boxes = face_recognition.face_locations(rgb,
      model='hog',)
   encodings = face_recognition.face_encodings(rgb, boxes)

   # initialize the list of names for each face detected
   names = []

   # loop over the facial embeddings
   for encoding in encodings:
      # attempt to match each face in the input image to our known
      # encodings
      matches = face_recognition.compare_faces(data["encodings"],
         encoding,tolerance=0.55)
      name = "Unknown"
      print (matches)

      # check to see if we have found a match
      if True in matches:
         # find the indexes of all matched faces then initialize a
         # dictionary to count the total number of times each face
         # was matched
         matchedIdxs = [i for (i, b) in enumerate(matches) if b]
         counts = {}

         # loop over the matched indexes and maintain a count for
         # each recognized face face
         for i in matchedIdxs:

            name = data["names"][i]
            counts[name] = counts.get(name, 0) + 1
            print(name,"================")
            if name not in detected_name:
               detected_name.append(str(name))
         print(counts, " rount ")
         # determine the recognized face with the largest number of
         # votes (note: in the event of an unlikely tie Python will
         # select first entry in the dictionary)
         name = max(counts, key=counts.get)
         print("result1111111", name)
   if len(detected_name)>0:
       emo=camclick(image)
       detected_name.append(emo)
   return ",".join(detected_name)

dname=rec_face_image("sample.png")
file_path = "sample.txt"
content = dname
with open(file_path, 'w') as file:
    file.write(content)

