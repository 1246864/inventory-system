# 进销存管理系统

<div align="center">

![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![SQLite](https://img.shields.io/badge/SQLite-3.x-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightblue.svg)

单人单机专用、网页做UI、可直接打包为Windows exe的极简进销存工具

[在线演示](http://8.138.7.19:5000) • [功能特性](#-功能特性) • [快速开始](#-快速开始) • [技术文档](#-技术文档)

</div>

---

## 📖 项目简介

本项目是一款专为单人单机环境设计的进销存管理系统，采用Python Flask后端 + Bootstrap 5前端架构，支持一键打包为Windows独立exe程序。

### 核心特点

- ✅ **零配置开箱即用**：无需安装数据库、无需配置环境
- ✅ **极简功能设计**：仅保留核心进销存功能，无冗余
- ✅ **网页UI界面**：现代SaaS风格设计，界面美观专业
- ✅ **本地安全运行**：仅监听127.0.0.1，绝对内网安全
- ✅ **一键打包EXE**：支持Windows 10双击运行，无需Python环境
- ✅ **智能心跳机制**：浏览器关闭时自动退出程序
- ✅ **数据持久化**：SQLite单文件存储，数据永不丢失

### 应用场景

- 🏪 小型商店库存管理
- 📦 个人仓库物品管理
- 🛒 电商订单库存跟踪
- 💼 小型企业进销存

---

## 🌟 功能特性

### 核心功能

| 模块 | 功能 | 说明 |
|------|------|------|
| **首页仪表盘** | 数据概览 | 总商品数、库存总价值、今日入库/出库金额 |
| **商品管理** | CRUD操作 | 商品新增、编辑、删除、列表查询 |
| **入库管理** | 入库登记 | 新增入库单、自动计算金额、更新库存 |
| **出库管理** | 出库登记 | 新增出库单、智能库存检查、扣减库存 |
| **库存明细** | 实时查询 | 实时库存、模糊搜索、流水追溯 |

### 技术特性

- 🔄 **心跳检测机制**：每5秒发送心跳，60秒无响应自动退出
- 🎨 **现代UI设计**：渐变色主题、玻璃拟态、流畅动画
- 📱 **响应式布局**：完美适配各种屏幕尺寸
- 🔒 **本地安全运行**：仅监听127.0.0.1，禁止外网访问
- 💾 **SQLite数据库**：单文件存储，无需额外数据库服务
- 🚀 **一键打包部署**：PyInstaller打包，无需Python环境

---

## 🛠️ 技术栈

### 后端技术

| 技术 | 版本 | 用途 |
|------|------|------|
| **Python** | 3.6+ | 核心开发语言 |
| **Flask** | 2.0+ | Web框架 |
| **SQLite** | 3.x | 数据库 |
| **sqlite3** | 内置 | Python数据库驱动 |

### 前端技术

| 技术 | 版本 | 用途 |
|------|------|------|
| **Bootstrap** | 5.3.0 | UI框架 |
| **Font Awesome** | 6.4.0 | 图标库 |
| **Inter Font** | 最新 | 字体 |
| **原生JavaScript** | ES6+ | 交互逻辑 |

### 打包工具

| 工具 | 版本 | 用途 |
|------|------|------|
| **PyInstaller** | 最新 | Windows exe打包 |

---

## 📁 项目结构

```
进销存系统/
├── app.py                 # Flask主程序
├── database.py            # 数据库操作封装
├── requirements.txt       # Python依赖列表
├── build.spec            # PyInstaller打包配置
├── build.bat             # Windows打包脚本
├── build.sh              # Linux打包脚本
├── build-windows.bat     # Windows智能打包脚本
├── README.md             # 项目说明文档
├── 打包说明.md            # 打包使用说明
└── templates/            # HTML模板目录
    ├── base.html         # 基础模板（导航栏）
    ├── index.html        # 首页/仪表盘
    ├── products.html     # 商品管理
    ├── inbound.html      # 入库管理
    ├── outbound.html     # 出库管理
    ├── inventory.html    # 库存明细
    └── inventory_detail.html  # 库存详情
```

---

## 🚀 快速开始

### 方式一：Python脚本运行

#### 1. 安装Python环境

确保已安装Python 3.6或更高版本

下载地址：https://www.python.org/downloads/

#### 2. 安装依赖

```bash
pip install -r requirements.txt
```

#### 3. 启动程序

```bash
python app.py
```

程序启动后会自动：
- 初始化SQLite数据库 `inventory.db`
- 启动Web服务在 `http://127.0.0.1:5000`
- 自动打开浏览器访问系统

#### 4. 使用系统

打开浏览器访问 http://127.0.0.1:5000 开始使用

---

### 方式二：Windows EXE打包运行

#### 1. 下载项目

将整个项目文件夹下载到Windows电脑

#### 2. 一键打包

双击运行 `build-windows.bat` 脚本

脚本会自动：
- 检查Python环境
- 检查并安装依赖（Flask、PyInstaller）
- 清理旧文件
- 执行打包

#### 3. 获取程序

打包完成后，在 `dist` 文件夹中找到 `进销存系统.exe`

#### 4. 使用程序

1. 将 `进销存系统.exe` 复制到任意文件夹
2. 双击运行
3. 数据库文件 `inventory.db` 会自动创建在exe同级目录
4. 右键exe → 发送到桌面快捷方式，方便日常使用

---

## 📖 使用指南

### 1. 首页/仪表盘

- 查看核心数据卡片（总商品数、库存总价值、今日入库/出库金额）
- 查看最近10条入出库记录
- 快速操作入口

### 2. 商品管理

- **添加商品**：填写商品名称、规格、单位、成本价、售价、备注
- **编辑商品**：点击编辑按钮修改商品信息
- **删除商品**：删除无库存的商品
- **查询商品**：列表展示所有商品，支持排序

### 3. 入库管理

- **新增入库**：选择商品、填写数量、单价、备注
- **自动计算**：系统自动计算入库总金额
- **库存更新**：自动增加商品库存
- **历史查询**：支持按时间范围筛选入库记录

### 4. 出库管理

- **新增出库**：选择商品、填写数量、单价、备注
- **库存检查**：智能检查库存，防止超卖
- **库存扣减**：自动减少商品库存
- **历史查询**：支持按时间范围筛选出库记录

### 5. 库存明细

- **实时库存**：查看所有商品的实时库存
- **模糊搜索**：按商品名称搜索
- **库存价值**：显示库存总价值
- **流水追溯**：查看单个商品的完整入出库流水

---

## 🔧 技术文档

### 核心技术原理

#### 1. Flask Web框架

**Flask** 是一个轻量级的Python Web框架，适合快速开发Web应用。

**核心概念：**
- **路由（Route）**：定义URL到Python函数的映射
- **模板（Template）**：使用Jinja2模板引擎渲染HTML
- **请求（Request）**：处理HTTP请求（GET、POST等）
- **响应（Response）**：返回HTTP响应（HTML、JSON等）

**示例代码：**
```python
@app.route('/products')
def products():
    """商品管理页面"""
    products = get_all_products()
    return render_template('products.html', products=products)
```

#### 2. SQLite数据库

**SQLite** 是一个轻量级的嵌入式数据库，无需独立服务器。

**特点：**
- 单文件存储，无需配置
- 支持标准SQL语法
- 事务支持，保证数据一致性
- Python内置sqlite3驱动

**数据库设计：**
```sql
-- 商品表
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    spec TEXT,
    unit TEXT,
    cost_price REAL NOT NULL DEFAULT 0,
    sell_price REAL NOT NULL DEFAULT 0,
    stock INTEGER NOT NULL DEFAULT 0,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 入库记录表
CREATE TABLE inbound_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    total_amount REAL NOT NULL,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 出库记录表
CREATE TABLE outbound_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    total_amount REAL NOT NULL,
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 3. 心跳检测机制

**心跳机制**用于检测浏览器是否关闭，实现自动退出程序。

**工作原理：**

**前端（浏览器）：**
```javascript
// 每5秒发送一次心跳
function sendHeartbeat() {
    fetch('/heartbeat', {
        method: 'POST',
        keepalive: true  // 确保信号可靠发送
    }).catch(function() {
        console.log('无法发送心跳信号');
    });
}

// 定时发送心跳
setInterval(sendHeartbeat, 5000);
```

**后端（服务器）：**
```python
# 记录最后一次心跳时间
last_heartbeat = time.time()
heartbeat_timeout = 60  # 60秒无心跳则退出

def check_heartbeat():
    """后台检测心跳，超时则退出程序"""
    global last_heartbeat
    while True:
        time.sleep(2)  # 每2秒检查一次
        if time.time() - last_heartbeat > heartbeat_timeout:
            print('检测到浏览器已关闭，退出程序...')
            os._exit(0)

@app.route('/heartbeat', methods=['POST'])
def heartbeat():
    """接收心跳信号"""
    global last_heartbeat
    last_heartbeat = time.time()
    return 'OK'
```

#### 4. PyInstaller打包

**PyInstaller** 是一个将Python程序打包为独立exe的工具。

**打包原理：**
- 分析Python代码依赖
- 打包Python解释器和所有依赖库
- 生成独立的可执行文件
- 无需目标机器安装Python

**打包配置（build.spec）：**
```python
a = Analysis(
    ['app.py'],                    # 主程序入口
    datas=[('templates', 'templates')],  # 打包模板文件
    hiddenimports=['flask', 'jinja2'],   # 隐式导入
)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='进销存系统',
    console=False,  # 不显示控制台窗口
    icon=None,
)
```

#### 5. 模板引擎（Jinja2）

**Jinja2** 是Flask使用的模板引擎，支持动态渲染HTML。

**基本语法：**
```html
<!-- 变量输出 -->
{{ variable }}

<!-- 条件判断 -->
{% if condition %}
  ...
{% endif %}

<!-- 循环 -->
{% for item in items %}
  ...
{% endfor %}

<!-- 模板继承 -->
{% extends "base.html" %}
{% block content %}
  ...
{% endblock %}
```

#### 6. Bootstrap 5 UI框架

**Bootstrap** 是一个流行的前端UI框架，提供响应式设计。

**核心组件：**
- **导航栏（Navbar）**：顶部导航
- **卡片（Card）**：内容容器
- **表格（Table）**：数据展示
- **表单（Form）**：用户输入
- **按钮（Button）**：交互元素
- **徽章（Badge）**：状态标识

#### 7. 数据库操作封装

**数据库操作模块（database.py）** 封装了所有数据库操作。

**设计模式：**
- **单一职责**：每个函数只做一件事
- **错误处理**：捕获异常，返回友好提示
- **事务管理**：确保数据一致性

**示例代码：**
```python
def add_inbound_record(product_id, product_name, quantity, unit_price, remark=''):
    """新增入库记录"""
    total_amount = quantity * unit_price
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 使用事务确保数据一致性
    cursor.execute('''
        INSERT INTO inbound_records (product_id, product_name, quantity, unit_price, total_amount, remark)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (product_id, product_name, quantity, unit_price, total_amount, remark))
    
    cursor.execute('''
        UPDATE products SET stock = stock + ? WHERE id = ?
    ''', (quantity, product_id))
    
    conn.commit()
    conn.close()
```

---

## 🔐 安全设计

### 1. 本地运行策略

**监听地址限制：**
```python
app.run(host='127.0.0.1', port=5000)
```
- 仅监听本地回环地址
- 禁止外网访问
- 绝对内网安全

### 2. 无认证设计

**设计理念：**
- 单人单机使用场景
- 内网环境绝对安全
- 无需登录验证
- 开箱即用

### 3. 数据安全

**SQLite事务：**
- 自动事务管理
- 原子性操作
- 数据一致性保证

---

## 🐛 常见问题

### Q1: 双击exe没反应？

**A:** 可能是防火墙拦截，请将exe添加到信任列表。

### Q2: 浏览器没自动打开？

**A:** 等待几秒后手动访问 http://127.0.0.1:5000

### Q3: 数据库文件找不到？

**A:** 确保 `inventory.db` 和 `进销存系统.exe` 在同一目录。

### Q4: 打包后数据丢失？

**A:** 确保将 `inventory.db` 文件放在exe同级目录。

### Q5: 出库失败提示库存不足？

**A:** 系统会自动检查库存，当前库存小于出库数量时无法出库。

### Q6: 更新程序后数据还在吗？

**A:** 只要 `inventory.db` 文件在同一目录，数据不会丢失。

### Q7: 如何修改端口？

**A:** 编辑 `app.py` 最后一行，修改 `port=5000` 为其他端口。

### Q8: 如何显示控制台窗口？

**A:** 编辑 `build.spec`，将 `console=False` 改为 `console=True`。

---

## 📚 开发文档

### 环境要求

- Python 3.6+
- Flask 2.0+
- SQLite 3.x

### 开发流程

1. **克隆项目**
```bash
git clone <repository-url>
cd 进销存系统
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **运行开发服务器**
```bash
python app.py
```

4. **访问系统**
```
http://127.0.0.1:5000
```

### 代码规范

- 遵循PEP 8编码规范
- 使用中文注释
- 函数和变量使用英文命名
- 数据库操作使用参数化查询，防止SQL注入

### 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

---

## 📊 性能优化

### 数据库优化

- 使用索引加速查询
- 批量操作减少事务次数
- 连接池管理

### 前端优化

- CDN加载静态资源
- 压缩CSS和JS
- 浏览器缓存策略

### 打包优化

- 排除不必要的依赖
- 使用UPX压缩
- 单文件模式减小体积

---

## 🗺️ 未来规划

- [ ] 数据导出功能（Excel）
- [ ] 数据统计图表
- [ ] 批量导入商品
- [ ] 商品分类管理
- [ ] 供应商/客户管理
- [ ] 销售订单管理
- [ ] 数据备份恢复
- [ ] 多语言支持

---

## 📝 更新日志

### v1.0.0 (2024-03-20)

- ✨ 初始版本发布
- ✅ 核心进销存功能
- ✅ 现代UI设计
- ✅ 心跳检测机制
- ✅ 一键打包部署

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 👥 联系方式

- 项目地址：[GitHub](https://github.com/yourusername/inventory-system)
- 问题反馈：[Issues](https://github.com/yourusername/inventory-system/issues)
- 邮箱：your.email@example.com

---

## 🙏 致谢

感谢以下开源项目：

- [Flask](https://flask.palletsprojects.com/)
- [Bootstrap](https://getbootstrap.com/)
- [Font Awesome](https://fontawesome.com/)
- [PyInstaller](https://pyinstaller.org/)

---

<div align="center">

**如果这个项目对您有帮助，请给个⭐️支持一下！**

Made with ❤️ by Your Name

</div>