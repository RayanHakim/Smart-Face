import cv2
import os
import time

class SecurityAction:
    def __init__(self, output_dir="intruders"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def trigger_alert(self, intruder_frame):
        print("[⚠️] PERINGATAN: Wajah Asing Terdeteksi!")
        
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = os.path.join(self.output_dir, f"intruder_{timestamp}.jpg")
        cv2.imwrite(filename, intruder_frame)
        print(f"[📸] Foto penyusup disimpan di: {filename}")