# 训练过程

## 训练命令

### YOLO11n模型训练

```bash
yolo detect train data=data.yaml model=yolo11n.pt pretrained=True project=Fight name=11n epochs=100 batch=32 imgsz=640 device=0
```

### YOLO11m模型训练

```bash
yolo detect train data=data.yaml model=yolo11m.pt pretrained=True project=Fight name=11m epochs=100 batch=48 imgsz=640 device=0
```

**参数说明**: `pretrained=True` 表示使用在大型数据集（如COCO）上预训练的模型权重作为初始权重。这有助于加速模型收敛，提高检测精度，尤其是在自定义数据集较小的情况下。

## 训练参数

### YOLO11n模型参数
- 图像尺寸: 640x640
- 批次大小: 32
- 训练轮数: 100
- 模型:yolo11n.pt

参数设置说明：640x640的图像尺寸是目标检测任务中的主要分辨率，能够在细节保留和计算效率之间取得平衡。批次大小32适合在单GPU环境下进行训练，既充分利用了GPU内存，又保证了训练的稳定性。100个训练轮数经过实验验证，能够在不引起过拟合的情况下充分训练模型。

### YOLO11m模型参数
- 图像尺寸: 640x640
- 批次大小: 48
- 训练轮数: 100
- 模型:yolo11m.pt

参数设置说明：YOLO11m模型参数设置与YOLO11n类似，但批次大小增加到48以充分利用其更大的模型容量。较大的批次大小有助于稳定训练过程，同时充分利用GPU资源。100个训练轮数同样经过实验验证，能够在不引起过拟合的情况下充分训练模型。

## 训练监控

- 使用Weights & Biases (wandb)监控训练过程（推荐）
- 直接实时观看终端输出结果（不知道什么情况整太久了，有时候有时候没有就放弃了，未成功使用wandb，只能通过终端查看）
- 注意：用户需要自行注册wandb账户并设置API密钥，才能使用wandb监控训练过程。

## 训练结果

### YOLO11n模型训练结果

```
Ultralytics 8.3.179 🚀 Python-3.11.8 torch-2.2.2+cu121 CUDA:0 (NVIDIA GeForce RTX 3090, 24154MiB)
YOLO11n summary (fused): 100 layers, 2,582,737 parameters, 0 gradients, 6.3 GFLOPs
Class     Images  Instances      Box(P          R      mAP50  m
all          350        849      0.511       0.56       0.54      0.325
fight        313        320      0.806      0.883      0.905      0.564
nofight      218        518       0.63      0.523      0.582      0.329
ready          9         11     0.0972      0.273      0.135     0.081
```

### YOLO11m模型训练结果

```
Ultralytics 8.3.179 🚀 Python-3.11.8 torch-2.2.2+cu121 CUDA:0 (NVIDIA GeForce RTX 4090, 24111MiB)
YOLO11m summary (fused): 125 layers, 20,032,345 parameters, 0 gradients, 67.7 GFLOPs
Class     Images  Instances      Box(P          R      mAP50  m
all          350        849      0.697       0.47      0.549      0.331
fight        313        320      0.907      0.819      0.908      0.569
nofight      218        518      0.834      0.408      0.617      0.358
ready          9         11      0.351      0.182      0.122     0.0674
```

## 模型对比与选择建议

根据以上训练结果，我们可以对YOLO11n和YOLO11m模型进行对比分析：

### 性能对比

1. **参数量和计算复杂度**:
   - YOLO11n: 2,582,737 参数, 6.3 GFLOPs
   - YOLO11m: 20,032,345 参数, 67.7 GFLOPs
   - YOLO11m的参数量和计算复杂度显著高于YOLO11n，约为其8倍
2. **fight类别检测**:
   - YOLO11n: P=0.806, R=0.883, mAP50=0.905
   - YOLO11m: P=0.907, R=0.819, mAP50=0.908
   - YOLO11m在精确率上显著提升，召回率略有下降，但mAP50基本持平

### 选择建议

1. **如果追求更高的检测精度且计算资源充足**:
   - 推荐选择YOLO11m模型，它在少部分指标上优于YOLO11n，毕竟打架行为模型训练差不太多
2. **综合考虑**:
   - 在本项目中，考虑到fight是公共场所打架行为检测任务为主要任务，YOLO11m在关键指标上的提升可能更有利于实际应用效果，建议优先考虑YOLO11m模型来做训练
