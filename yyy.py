import cv2 # Import library OpenCV

#Membuka kamera (0 kamera default) 
kamera = cv2.VideoCapture(0)

while True:
    #Membaca frame dari webcam 
    ret, frame = kamera.read()

    # Menampilkan frame di jendela 
    cv2.imshow("Raefal", frame)

    #Tekan tombol 'q' untuk keluar 
    if cv2.waitKey(1) & 0xFF == ord('q'): break

#Menutup kamera dan jendela 
kamera.release() 
cv2.destroyAllWindows()
