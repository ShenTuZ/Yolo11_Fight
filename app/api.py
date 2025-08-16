import cv2
import torch
from ultralytics import YOLO

# 加载模型
model = YOLO('models/best11n.pt')  # 或 'models/best11m.pt' 

# 加载图像
image_path = 'test.jpeg'  # 替换为你的图像路径
image = cv2.imread(image_path)

# 调整图像大小为640x640
image = cv2.resize(image, (640, 640))

# 执行检测
results = model(image)

# 绘制结果
result = results[0]
annotated_image = result.plot()

# 保存标注后的图像
output_path = 'output.jpg'  # 替换为你想要的输出路径
cv2.imwrite(output_path, annotated_image)

print(f"检测完成。结果已保存到 {output_path}")