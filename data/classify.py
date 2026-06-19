import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
import os
import shutil

# 1. Khởi tạo Model
model = MobileNetV2(weights='imagenet')

# 2. Từ điển gom nhóm các nhãn ImageNet về 10 loài mục tiêu
TARGET_ANIMALS = {
    'Ngua': ['sorrel', 'war_horse'],
    'Ngua_van': ['zebra'],
    'Voi': ['African_elephant', 'Indian_elephant', 'tusker'],
    'Bo': ['ox', 'bull'],
    'Ho': ['tiger'],
    
    'Bao': ['leopard', 'cheetah', 'jaguar'],
    'Su_tu': ['lion'],
    'Cuu': ['ram', 'sheep'],
    'Lac_da': ['Arabian_camel'],
    'Lon': ['hog', 'pig']
}

def classify_images(source_dir, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for img_name in os.listdir(source_dir):
        img_path = os.path.join(source_dir, img_name)
        if not img_name.lower().endswith(('.jpg', '.jpeg', '.png')):
            continue

        try:
            # Tiền xử lý ảnh
            img = image.load_img(img_path, target_size=(224, 224))
            x = image.img_to_array(img)
            x = np.expand_dims(x, axis=0)
            x = preprocess_input(x)

            # Dự đoán
            preds = model.predict(x, verbose=0)
            # Lấy top 3 dự đoán cao nhất
            decoded = decode_predictions(preds, top=3)[0]

            # Kiểm tra xem có thuộc 10 loài mục tiêu không
            found = False
            for _, label, prob in decoded:
                for species, keywords in TARGET_ANIMALS.items():
                    if label in keywords and prob > 0.3: # Độ tin cậy trên 30%
                        # Tạo thư mục loài nếu chưa có
                        species_path = os.path.join(output_dir, species)
                        if not os.path.exists(species_path):
                            os.makedirs(species_path)
                        
                        # Copy ảnh vào thư mục loài
                        shutil.copy(img_path, os.path.join(species_path, img_name))
                        print(f"✅ {img_name} -> {species} ({prob*100:.1f}%)")
                        found = True
                        break
                if found: break
            
            if not found:
                print(f"❌ {img_name} không thuộc 10 loài mục tiêu.")

        except Exception as e:
            print(f"⚠️ Lỗi xử lý {img_name}: {e}")

# Chạy thử nghiệm
classify_images('path/to/raw_data', 'path/to/classified_data')