import cv2
import sys
import os
from face_verifier import FaceVerifier
from security_action import SecurityAction

def register_owner_flow(cap, owner_path):
    print("\n[📸] REGISTRASI WAJAH OWNER BARU")
    print("1. Posisikan wajah dengan jelas di depan kamera.")
    print("2. Tekan [SPASI] untuk capture / ambil foto wajah.")
    print("3. Tekan [Q] untuk batal.\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[🔴] Gagal mengakses kamera.")
            return False

        display_frame = frame.copy()
        cv2.putText(display_frame, "Tekan [SPASI] untuk Ambil Foto Wajah", (20, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        
        cv2.imshow("Smart-Face: Register Owner", display_frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == 32: 
            cv2.imwrite(owner_path, frame)
            print(f"[🟢] Wajah owner disimpan sebagai '{owner_path}'")
            cv2.destroyWindow("Smart-Face: Register Owner")
            return True
            
        elif key == ord('q'):
            cv2.destroyWindow("Smart-Face: Register Owner")
            return False

def main():
    print("[🟢] Memulai Sistem Smart-Face...")

    OWNER_FILE = "owner.jpg"
    verifier = FaceVerifier(owner_image_path=OWNER_FILE)
    action = SecurityAction()
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[🔴] Gagal membuka kamera laptop.")
        return

    if not verifier.is_owner_registered():
        success = register_owner_flow(cap, OWNER_FILE)
        if not success:
            print("[🔴] Registrasi dibatalkan. Menutup aplikasi.")
            cap.release()
            return

    stranger_count = 0 
    print("\n[🟢] Sistem Aktif. Memulai mode pengamanan...")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        analysis_frame = frame.copy()
        is_owner = verifier.verify_face(analysis_frame)
        
        if is_owner:
            status_text = "Owner Verified"
            color = (0, 255, 0)
            stranger_count = 0  
        else:
            status_text = "Scanning / Unknown"
            color = (0, 0, 255)
            stranger_count += 1
            
        if stranger_count > 12:
            status_text = "INTRUDER ALERT!"
            action.trigger_alert(frame)
            stranger_count = 0 
            
        cv2.putText(frame, f"Status: {status_text}", (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        
        cv2.imshow("Smart-Face Monitor", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()