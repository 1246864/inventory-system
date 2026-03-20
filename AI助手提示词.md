# 进销存系统 - AI助手提示词

## 项目概述

这是一个单人单机版进销存管理系统，基于Flask开发的Web应用，可以打包为Windows EXE独立运行。

**核心特点：**
- 单人单机使用，仅监听127.0.0.1:5000
- 无需登录验证，打开即用
- SQLite单文件数据库，无需额外数据库服务
- 精美的现代化UI设计
- 支持打包为Windows EXE
- MIT开源协议

## 技术栈

**后端：**
- Python 3.6+
- Flask 2.0.3（Web框架）
- SQLite3（内置数据库）
- PyInstaller（打包工具）

**前端：**
- Bootstrap 5.3.0（UI框架）
- Font Awesome 6.x（图标库）
- Inter Font（Google Fonts）
- Jinja2模板引擎

**核心文件：**
- `app.py` - Flask主程序
- `database.py` - 数据库操作封装
- `templates/` - HTML模板目录

## 项目结构

```
py进销存/
├── app.py                    # Flask主程序（路由、业务逻辑）
├── database.py               # 数据库操作封装
├── requirements.txt          # 依赖列表
├── build-windows.bat         # Windows一键打包脚本
├── build.bat                 # Linux打包脚本
├── build.spec                # PyInstaller配置
├── README.md                 # 项目文档
├── 打包说明.md               # 打包指南
├── LICENSE                   # MIT协议
├── .gitignore               # Git忽略文件
└── templates/               # HTML模板
    ├── base.html            # 基础模板（导航栏、布局）
    ├── index.html           # 首页/仪表盘
    ├── products.html        # 商品管理页
    ├── inbound.html         # 入库管理页
    ├── outbound.html        # 出库管理页
    ├── inventory.html       # 库存明细页
    └── inventory_detail.html # 库存流水详情页
```

## 数据库设计

**数据库文件：** `inventory.db`（SQLite3）

**表结构：**

### 1. 商品表 (products)
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,           -- 商品名称
    spec TEXT,                    -- 规格
    unit TEXT,                    -- 单位
    cost_price REAL DEFAULT 0,    -- 成本价
    sell_price REAL DEFAULT 0,    -- 售价
    stock INTEGER DEFAULT 0,      -- 当前库存
    remark TEXT,                  -- 备注
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### 2. 入库记录表 (inbound_records)
```sql
CREATE TABLE inbound_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,  -- 关联商品ID
    product_name TEXT NOT NULL,   -- 商品名称（冗余字段）
    quantity INTEGER NOT NULL,    -- 入库数量
    unit_price REAL NOT NULL,     -- 入库单价
    total_amount REAL NOT NULL,   -- 总金额
    remark TEXT,                  -- 备注
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id)
)
```

### 3. 出库记录表 (outbound_records)
```sql
CREATE TABLE outbound_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,  -- 关联商品ID
    product_name TEXT NOT NULL,   -- 商品名称（冗余字段）
    quantity INTEGER NOT NULL,    -- 出库数量
    unit_price REAL NOT NULL,     -- 出库单价
    total_amount REAL NOT NULL,   -- 总金额
    remark TEXT,                  -- 备注
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id)
)
```

## 核心功能说明

### 1. 首页/仪表盘 (index)
**路由：** `@app.route('/')`
**功能：**
- 展示数据卡片（总商品数、库存总价值、今日入库/出库金额）
- 显示最近10条入出库记录
- 使用 `get_dashboard_stats()` 和 `get_recent_records()` 函数

### 2. 商品管理 (products)
**路由：**
- `@app.route('/products')` - 列表页
- `@app.route('/products/add', methods=['POST'])` - 添加商品
- `@app.route('/products/edit/<int:product_id>', methods=['POST'])` - 编辑商品
- `@app.route('/products/delete/<int:product_id>', methods=['POST'])` - 删除商品

**验证逻辑：**
- 商品名称不能为空
- 价格不能为负数
- 有库存的商品不能删除

### 3. 入库管理 (inbound)
**路由：**
- `@app.route('/inbound')` - 列表页（支持时间范围筛选）
- `@app.route('/inbound/add', methods=['POST'])` - 新增入库

**流程：**
1. 选择商品
2. 填写入库数量（必须>0）
3. 填写单价
4. 自动计算总金额
5. 更新商品库存（增加）
6. 记录入库明细

### 4. 出库管理 (outbound)
**路由：**
- `@app.route('/outbound')` - 列表页（支持时间范围筛选）
- `@app.route('/outbound/add', methods=['POST'])` - 新增出库

**流程：**
1. 选择商品
2. 填写出库数量（必须>0）
3. 检查库存是否充足
4. 填写单价
5. 自动计算总金额
6. 更新商品库存（减少）
7. 记录出库明细

### 5. 库存明细 (inventory)
**路由：**
- `@app.route('/inventory')` - 列表页（支持模糊搜索）
- `@app.route('/inventory/detail/<int:product_id>')` - 流水详情页

**功能：**
- 显示所有商品实时库存
- 支持按商品名称模糊搜索
- 查看单个商品的完整入出库流水

## 心跳检测机制

**目的：** 浏览器关闭时自动退出服务器程序

**前端实现（templates/base.html）：**
```javascript
// 每5秒发送一次心跳
function sendHeartbeat() {
    fetch('/heartbeat', {
        method: 'POST',
        keepalive: true
    }).catch(function() {
        console.log('无法发送心跳信号');
    });
}

setInterval(sendHeartbeat, 5000);
```

**后端实现（app.py）：**
```python
# 全局变量
last_heartbeat = time.time()
heartbeat_timeout = 60  # 60秒无心跳则退出

# 接收心跳的路由
@app.route('/heartbeat', methods=['POST'])
def heartbeat():
    global last_heartbeat
    last_heartbeat = time.time()
    return 'OK'

# 后台检测线程
def check_heartbeat():
    global last_heartbeat
    while True:
        time.sleep(2)  # 每2秒检查一次
        if time.time() - last_heartbeat > heartbeat_timeout:
            print('检测到浏览器已关闭，退出程序...')
            os._exit(0)

# 启动检测线程
heartbeat_thread = threading.Thread(target=check_heartbeat)
heartbeat_thread.daemon = True
heartbeat_thread.start()
```

**配置说明：**
- 心跳间隔：5秒
- 超时阈值：60秒（防止浏览器切后台休眠导致误触发）
- 检测频率：每2秒

## Flask路由配置

**app.py核心路由：**

```python
# 页面路由
@app.route('/')                    # 首页
@app.route('/products')            # 商品管理
@app.route('/inbound')             # 入库管理
@app.route('/outbound')            # 出库管理
@app.route('/inventory')           # 库存明细
@app.route('/inventory/detail/<int:product_id>')  # 库存详情

# API路由
@app.route('/products/add', methods=['POST'])
@app.route('/products/edit/<int:product_id>', methods=['POST'])
@app.route('/products/delete/<int:product_id>', methods=['POST'])
@app.route('/inbound/add', methods=['POST'])
@app.route('/outbound/add', methods=['POST'])
@app.route('/heartbeat', methods=['POST'])  # 心跳接口
@app.route('/shutdown', methods=['POST'])   # 退出接口
```

## 数据库操作函数（database.py）

**初始化：**
```python
def init_database():
    """初始化数据库表"""
```

**商品操作：**
```python
def get_all_products()                    # 获取所有商品
def get_product_by_id(product_id)         # 根据ID获取商品
def add_product(name, spec, unit, cost_price, sell_price, remark)
def update_product(product_id, name, spec, unit, cost_price, sell_price, remark)
def delete_product(product_id)
```

**入库操作：**
```python
def get_inbound_records(start_date=None, end_date=None)
def get_inbound_records_by_product_id(product_id)
def add_inbound_record(product_id, product_name, quantity, unit_price, remark)
```

**出库操作：**
```python
def get_outbound_records(start_date=None, end_date=None)
def get_outbound_records_by_product_id(product_id)
def add_outbound_record(product_id, product_name, quantity, unit_price, remark)
```

**统计查询：**
```python
def get_dashboard_stats()                  # 获取仪表盘统计数据
def get_recent_records(limit=10)           # 获取最近记录
```

## PyInstaller打包配置

**build.spec配置：**

```python
# 分析模式
a = Analysis(['app.py'],
             pathex=[],
             binaries=[],
             datas=[('templates', 'templates')],  # 模板文件夹
             hiddenimports=[],
             hookspath=[],
             hooksconfig={},
             runtime_hooks=[],
             excludes=[],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)

# EXE配置
exe = EXE(pyz,
          a.scripts,
          a.binaries,
          a.zipfiles,
          a.datas,
          [],
          name='进销存系统',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          upx_exclude=[],
          runtime_tmpdir=None,
          console=False,  # 不显示控制台窗口
          disable_windowed_traceback=False,
          argv_emulation=False,
          target_arch=None,
          codesign_identity=None,
          entitlements_file=None)
```

**打包命令：**
```bash
pyinstaller --clean --onefile --noconsole --name "进销存系统" --add-data "templates;templates" app.py
```

## 打包脚本说明

**build-windows.bat完整流程：**

```
[1/6] 检查Python环境
  └─ python --version

[2/6] 安装项目依赖包
  └─ pip install -r requirements.txt
  └─ 失败自动重试

[3/6] 检查打包工具PyInstaller
  └─ pip install pyinstaller（如未安装）

[4/6] 验证所有依赖
  ├─ 验证 Flask
  ├─ 验证 SQLite3
  └─ 验证 templates 文件夹

[5/6] 清理旧的打包文件
  ├─ 删除 build/
  ├─ 删除 dist/
  └─ 删除 *.spec

[6/6] 开始打包
  └─ pyinstaller 打包命令
```

## 路径处理（关键）

**PyInstaller打包后的路径处理：**

```python
# app.py中处理模板路径
if getattr(sys, 'frozen', False):
    # 打包后的路径
    BASE_PATH = sys._MEIPASS
    TEMPLATE_PATH = os.path.join(BASE_PATH, 'templates')
else:
    # 开发环境路径
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))
    TEMPLATE_PATH = os.path.join(BASE_PATH, 'templates')

# database.py中处理数据库路径
if getattr(sys, 'frozen', False):
    # 打包后的路径 - 使用exe所在目录
    DB_DIR = os.path.dirname(sys.executable)
else:
    # 开发环境路径
    DB_DIR = os.path.dirname(os.path.abspath(__file__))

DB_FILE = os.path.join(DB_DIR, 'inventory.db')
```

**重要：**
- 模板文件路径使用 `sys._MEIPASS`
- 数据库文件路径使用 `sys.executable` 目录
- 确保打包后数据库文件在exe同级目录

## UI设计规范

**颜色方案（SaaS风格）：**
- 主色调：紫色渐变 (#667eea → #764ba2)
- 成功色：绿色渐变 (#11998e → #38ef7d)
- 危险色：红色渐变 (#eb3349 → #f45c43)
- 背景：浅灰色 (#f5f7fa)
- 卡片背景：白色 + 玻璃拟态效果

**字体：**
- 主字体：Inter (Google Fonts)
- 图标：Font Awesome 6.x

**组件规范：**
- 卡片圆角：16px
- 按钮：渐变色 + 阴影
- 表格：斑马纹 + 悬停高亮
- 导航栏：固定顶部 + 渐变背景

## 开发指南

### 添加新功能步骤：

1. **数据库修改（如需要）：**
   - 在 `database.py` 中添加表定义
   - 在 `init_database()` 中执行CREATE TABLE
   - 编写对应的CRUD函数

2. **添加路由（app.py）：**
   ```python
   @app.route('/new-feature')
   def new_feature():
       # 业务逻辑
       return render_template('new_feature.html')
   ```

3. **创建模板（templates/new_feature.html）：**
   ```html
   {% extends "base.html" %}
   {% block content %}
   <!-- 页面内容 -->
   {% endblock %}
   ```

4. **更新导航栏（templates/base.html）：**
   - 在导航菜单中添加新页面链接

5. **测试：**
   - 运行 `python app.py` 测试功能
   - 打包测试 `build-windows.bat`

### 常见修改场景：

**场景1：修改心跳超时时间**
- 修改 `app.py` 中的 `heartbeat_timeout` 变量
- 默认60秒，可根据需要调整

**场景2：更改监听端口**
- 修改 `app.py` 最后的 `app.run(host='127.0.0.1', port=5000)`
- 注意同步修改浏览器打开的URL

**场景3：添加新的数据表**
- 在 `database.py` 的 `init_database()` 中添加
- 编写对应的CRUD函数
- 在app.py中调用新函数

**场景4：修改UI主题色**
- 在 `templates/base.html` 的 `<style>` 标签中修改CSS变量
- 所有页面会自动应用新主题

## 注意事项

**开发时：**
1. 使用 `python app.py` 运行进行开发
2. 修改HTML模板后刷新浏览器即可看到效果
3. 修改Python代码后需要重启Flask服务

**打包时：**
1. 确保所有依赖都在 `requirements.txt` 中
2. 确保 `templates` 文件夹存在且包含所有模板
3. 使用 `build-windows.bat` 一键打包
4. 打包完成后在 `dist/` 目录找到exe文件

**发布时：**
1. 更新版本号（如果需要）
2. 更新README.md中的版本信息
3. 提交到Git并推送到GitHub
4. 打包zip文件分享给用户

**路径处理：**
- 开发环境：使用 `os.path.dirname(os.path.abspath(__file__))`
- 打包环境：
  - 模板使用 `sys._MEIPASS`
  - 数据库使用 `os.path.dirname(sys.executable)`

**安全注意：**
- 仅监听127.0.0.1，不要改为0.0.0.0（除非有特殊需求）
- 不要添加登录验证（这是单人单机工具）
- 数据库文件在exe同级目录，可随时备份

## 常见问题解答

**Q: 如何添加新的商品字段？**
A: 修改数据库表结构、更新forms、修改模板

**Q: 如何导出数据？**
A: 在app.py中添加导出路由，使用pandas或csv库

**Q: 如何修改默认端口？**
A: 修改app.py中的app.run(port=新端口)

**Q: 打包后exe体积太大？**
A: 使用--exclude排除不需要的模块

**Q: 如何添加图表功能？**
A: 集成Chart.js或ECharts前端库

## 依赖版本

**requirements.txt：**
```
Flask==2.0.3
PyInstaller（打包时自动安装）
```

**Python版本要求：**
- 最低：Python 3.6
- 推荐：Python 3.8+

## 项目地址

- **GitHub：** https://github.com/1246864/inventory-system
- **协议：** MIT License

## 快速开始

**方式一：Python脚本运行**
```bash
pip install -r requirements.txt
python app.py
```

**方式二：Windows打包**
```cmd
build-windows.bat
```

---

**给AI的提示：**
在修改此项目时，请严格遵守以下原则：
1. 保持单人单机设计，不添加多用户功能
2. 保持127.0.0.1监听，不改为0.0.0.0
3. 保持SQLite单文件数据库，不更换数据库
4. 保持Bootstrap 5 CDN引入，不使用本地依赖
5. 修改后确保打包功能正常工作
6. 修改数据库结构时考虑向后兼容
7. 修改UI时保持现代化SaaS风格
8. 添加新功能时更新相关文档

以上信息应该能帮助您快速理解并修改此项目！
