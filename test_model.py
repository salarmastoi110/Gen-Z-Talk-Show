import tensorflow as tf

emotion_model = tf.keras.models.load_model("E:/Gen-Z Talk Show/face_emotion/emotion_model_saved")
print(emotion_model.summary())
