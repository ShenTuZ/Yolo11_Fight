# 代码拉取


## YOLO模型代码拉取

用于训练的YOLO模型相关代码需要从以下渠道获取：

1. **Ultralytics YOLOv11官方仓库**:
   ```bash
   git clone https://github.com/ultralytics/ultralytics.git
   cd ultralytics
   pip install -e .
   ```

2. **模型配置文件**:
   我拉取两个了YOLOv11模型：yolo11n和yolo11m
   ```bash
   # 拉取yolo11n模型
   yolo detect download model=yolo11n.pt
   
   # 拉取yolo11m模型
   yolo detect download model=yolo11m.pt
   ```
3. **具体操作步骤**:
   - 克隆主项目仓库后，进入项目根目录
   - 执行上述命令拉取Ultralytics YOLOv11代码
   - 安装YOLOv11依赖
   - 使用YOLO命令行工具下载yolo11n和yolo11m预训练模型