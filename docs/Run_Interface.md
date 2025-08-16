# 运行界面

## 使用训练好的模型进行预测

项目提供了两个预训练模型文件：

- `best11n.pt`: 基于YOLO11n架构的轻量级模型
- `best11m.pt`: 基于YOLO11m架构的高性能模型

可以使用`detect_fight.py`脚本对图像进行预测：

```python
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
```

将要检测的图像放在项目根目录下，并修改`image_path`变量指向该图像。运行脚本后，检测结果将保存为`output.jpg`。