import os
import cv2
import numpy as np
from PIL import Image

def train_model():

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    path="dataset"

    faces=[]
    ids=[]

    for file in os.listdir(path):

        img=Image.open(os.path.join(path,file)).convert('L')
        imgNp=np.array(img,'uint8')

        uid=int(file.split('.')[1])

        faces.append(imgNp)
        ids.append(uid)

    recognizer.train(faces,np.array(ids))

    if not os.path.exists("model"):
        os.makedirs("model")

    recognizer.save("model/trainingdata.yml")