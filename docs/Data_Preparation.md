# 数据准备

## 数据来源

数据集来自Roboflow平台：
[https://universe.roboflow.com/fall3/fight-yinjf/dataset/4](https://universe.roboflow.com/fall3/fight-yinjf/dataset/4)

## 数据集结构
下载只有train和valid，没有test集，所以我从train集中划分了一部分数据作为test集。
```
data/
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
└── test/
    ├── images/
    └── labels/
```

## 数据标注格式

使用YOLO格式标注：

```
<class_id> <x_center> <y_center> <width> <height>
```

其中，`<class_id>` 表示类别索引：

- 0: fight
- 1: nofight
- 2: ready

## 数据预处理

### 预处理步骤

- 自动定向：已应用
- 调整大小：拉伸至 640x640
- 灰度：已应用
- 自动调整对比度：使用自适应均衡

### 数据增强

每个训练示例的输出：7

- 翻转：水平
- 旋转：-15°至+15°之间
- 剪切：水平±15°，垂直±15°
- 亮度：-20%至+20%之间
- 曝光度：-10%至+10%之间
- 模糊：最高 1.2px
- 噪音：高达 1% 的像素