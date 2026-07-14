from ultralytics import YOLO

def main():
    model = YOLO("yolo26n.pt")
    model.train(data="data.yaml", epochs=100, imgsz=512, batch=16, device=0, project="Ket_Qua_Train", name="Phien_Ban_YOLO26")

if __name__ == '__main__':
    main()
