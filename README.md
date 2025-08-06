# 亚马逊产品爬虫

一个用于爬取亚马逊购物网站上空调和空气净化器产品信息的爬虫项目。

## 🎯 功能特性

- 🔍 搜索空调（air conditioner）和空气净化器（air purifier）
- 📄 爬取前10页搜索结果
- 📊 提取产品详细信息：
  - 产品型号
  - 电压要求
  - 品牌信息
  - 其他技术参数
- 🖼️ 下载产品图片（前3张）
- 💾 数据保存为JSON和CSV格式
- 📝 完整的日志记录

## 📁 项目结构

```
craw/
├── amazon_crawler.py      # 主要爬虫脚本
├── setup_conda.py         # Conda环境设置脚本
├── run_crawler.py         # 运行爬虫的简化脚本
├── requirements.txt       # Python依赖包
├── README.md             # 项目说明
├── data/                 # 数据输出目录
│   ├── products.json     # JSON格式数据
│   └── products.csv      # CSV格式数据
├── images/               # 图片下载目录
└── logs/                 # 日志文件目录
```

## 🚀 快速开始

### 方法一：使用Conda环境（推荐）

1. **创建Conda环境**
```bash
cd craw
python setup_conda.py
```

2. **激活环境**
```bash
conda activate amazon_crawler
```

3. **运行爬虫**
```bash
python run_crawler.py
```

### 方法二：手动设置

1. **创建Conda环境**
```bash
conda create -n amazon_crawler python=3.9
conda activate amazon_crawler
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **运行爬虫**
```bash
python amazon_crawler.py
```

## 📦 依赖包

- `requests`: HTTP请求库
- `beautifulsoup4`: HTML解析库
- `selenium`: 浏览器自动化
- `pandas`: 数据处理
- `fake-useragent`: 随机User-Agent
- `webdriver-manager`: Chrome驱动管理
- `Pillow`: 图片处理
- `tqdm`: 进度条显示

## 🔧 配置说明

### 搜索关键词
在 `amazon_crawler.py` 中修改：
```python
keywords = ["air conditioner", "air purifier"]
```

### 爬取页数
修改 `max_pages` 参数：
```python
self.search_products(keyword, max_pages=10)
```

### 输出目录
数据将保存在以下目录：
- `data/products.json`: JSON格式数据
- `data/products.csv`: CSV格式数据
- `images/`: 产品图片

## 📊 数据格式

### JSON格式示例
```json
{
  "title": "LG 12,000 BTU Smart WiFi Air Conditioner",
  "brand": "LG",
  "price": "399.99",
  "rating": "4.5 out of 5 stars",
  "reviews": "1,234",
  "url": "https://amazon.com/...",
  "images": ["image1.jpg", "image2.jpg", "image3.jpg"],
  "voltage": "115V",
  "model": "LW1216HR",
  "timestamp": "2024-01-01 12:00:00"
}
```

### CSV格式
包含所有产品信息的表格格式，便于Excel等工具分析。

## ⚠️ 注意事项

1. **遵守网站规则**: 请遵守亚马逊的robots.txt和使用条款
2. **请求频率**: 爬虫已设置适当的延迟，避免对服务器造成压力
3. **网络连接**: 确保网络连接稳定
4. **Chrome浏览器**: 需要安装Chrome浏览器
5. **存储空间**: 确保有足够的磁盘空间存储图片

## 🛠️ 故障排除

### 常见问题

1. **Chrome驱动问题**
```bash
# 重新安装Chrome驱动
pip install --upgrade webdriver-manager
```

2. **依赖安装失败**
```bash
# 升级pip
pip install --upgrade pip
# 重新安装依赖
pip install -r requirements.txt
```

3. **网络连接问题**
- 检查网络连接
- 尝试使用VPN
- 增加请求延迟

4. **内存不足**
- 减少爬取页数
- 关闭其他程序
- 增加系统内存

## 📈 性能优化

1. **多线程爬取**: 可以修改代码支持多线程
2. **代理池**: 使用代理IP避免被封
3. **数据库存储**: 使用数据库替代文件存储
4. **增量爬取**: 只爬取新增或更新的产品

## 📝 日志

爬虫运行时会生成详细的日志文件：
- `crawler.log`: 详细运行日志
- 控制台输出: 实时进度信息

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

MIT License

## ⚖️ 免责声明

本项目仅用于学习和研究目的。使用者需要遵守相关网站的使用条款和法律法规。作者不对使用本项目产生的任何后果承担责任。 