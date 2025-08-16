# 环境部署

## 硬件配置

系统支持以下GPU配置：
- RTX 3090，25.4 GB 显存
- RTX 4090，25.2 GB 显存

CPU: 16 核 AMD EPYC 9354
内存: 60.1 GB
硬盘: 751.6 GB
租用时间: 2025-08-16 11:23
租用平台: [Featurize](https://featurize.cn/)
## 软件环境

- 操作系统: Ubuntu (Docker环境)
- Docker: v26.1.0
- Python: v3.11.8
- PyTorch: v2.2.2
- TensorFlow: v2.16.1

## 模型与硬件匹配

- yolo11n: 使用 RTX 3090 GPU
- yolo11m: 使用 RTX 4090 GPU

## 依赖安装

```bash
pip install -r requirements.txt
```