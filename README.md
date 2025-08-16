# YOLO-Fight Detection Model

这是一个基于YOLOv11架构的预训练打架行为检测模型。

## 文档目录

1. [环境部署](docs/Environment_Setup.md)
2. [代码拉取](docs/Code_Pull.md)
3. [数据准备](docs/Data_Preparation.md)
4. [训练过程](docs/Training_Process.md)
5. [训练调试](docs/Training_Debug.md)
6. [运行界面](docs/Run_Interface.md)

## 使用方法

1. 安装依赖: `pip install -r requirements.txt`

## 模型文件

项目提供了两个预训练模型文件：

- `best11n.pt`: 基于YOLO11n架构的轻量级模型
- `best11m.pt`: 基于YOLO11m架构的高性能模型

由于模型文件较大，使用Git LFS进行管理。在克隆仓库后，需要安装Git LFS并拉取模型文件：

```bash
git lfs install
git lfs pull
```

如果没有安装Git LFS，模型文件将不会被正确下载。


## 直接运行检测脚本

项目提供了一个可以直接运行的Python脚本用于执行打架行为检测。

### 使用方法

1. 确保已安装依赖: `pip install -r requirements.txt`
2. 将待检测的图像文件重命名为 `test.jpeg` 并放置在项目根目录下
3. 运行检测脚本: `python app/api.py`

脚本将自动加载模型、处理图像并保存标注后的结果到 `output.jpg` 文件中。
