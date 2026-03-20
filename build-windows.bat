@echo off
chcp 65001 >nul
echo ========================================
echo   进销存系统 - Windows EXE 打包工具
echo ========================================
echo.

echo [1/6] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python，请先安装 Python 3.6+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Python %PYTHON_VERSION% 环境检测通过

echo.
echo [2/6] 安装项目依赖包...
echo 正在读取 requirements.txt...
if not exist requirements.txt (
    echo 错误: 未找到 requirements.txt 文件
    pause
    exit /b 1
)
echo 正在安装所有依赖（Flask等）...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if errorlevel 1 (
    echo 错误: 依赖包安装失败
    echo 正在尝试重试...
    pip install -r requirements.txt --default-timeout=100
    if errorlevel 1 (
        echo 错误: 依赖包安装重试失败
        pause
        exit /b 1
    )
)
echo ✓ 项目依赖安装完成

echo.
echo [3/6] 检查打包工具 PyInstaller...
where pyinstaller >nul 2>&1
if errorlevel 1 (
    echo [检测] 未找到 PyInstaller，正在自动安装...
    pip install pyinstaller -i https://pypi.tuna.tsinghua.edu.cn/simple
    if errorlevel 1 (
        echo 错误: PyInstaller 安装失败
        pause
        exit /b 1
    )
    echo ✓ PyInstaller 安装完成
) else (
    echo ✓ PyInstaller 已安装，跳过安装
)

echo.
echo [4/6] 验证所有依赖...
echo 正在验证 Flask...
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [警告] Flask 未正确安装，正在重新安装...
    pip install flask -i https://pypi.tuna.tsinghua.edu.cn/simple
)
echo ✓ Flask 验证通过

echo 正在验证 SQLite3...
python -c "import sqlite3" >nul 2>&1
if errorlevel 1 (
    echo [错误] SQLite3 未找到，Python环境可能有问题
    pause
    exit /b 1
)
echo ✓ SQLite3 验证通过

echo 正在验证 templates 文件夹...
if not exist templates (
    echo 错误: 未找到 templates 文件夹
    pause
    exit /b 1
)
echo ✓ templates 文件夹验证通过

echo.
echo [5/6] 清理旧的打包文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist *.spec del /q *.spec
echo ✓ 清理完成

echo.
echo [6/6] 开始打包（单文件模式）...
echo ========================================
echo 这可能需要3-5分钟，请耐心等待...
echo ========================================
echo.

pyinstaller --clean --onefile --noconsole --name "进销存系统" --add-data "templates;templates" app.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo   ❌ 打包失败
    echo ========================================
    echo 请检查上方错误信息
    echo 常见原因:
    echo 1. Python版本过低（需要3.6+）
    echo 2. 依赖包安装不完整
    echo 3. templates文件夹丢失或损坏
    echo 4. 网络连接问题
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   ✓ 打包成功！
echo ========================================
echo.
echo 📦 程序位置: dist\进销存系统.exe
echo 📁 文件大小:
for %%I in (dist\进销存系统.exe) do echo %%~zI 字节
for %%I in (dist\进销存系统.exe) do (
    set size=%%~zI
    set /a sizeMB=!size! / 1048576
    echo !sizeMB! MB
)
echo.
echo 📖 使用说明:
echo   1. 将 dist\进销存系统.exe 复制到任意文件夹
echo   2. 双击运行即可，无需安装 Python 环境
echo   3. 数据库文件 inventory.db 会自动生成在 exe 同级目录
echo   4. 右键exe → 发送到桌面快捷方式，方便日常使用
echo.
echo 🔍 常见问题:
echo   - 双击没反应: 检查防火墙设置，添加到信任列表
echo   - 浏览器未自动打开: 手动访问 http://127.0.0.1:5000
echo   - 被杀毒软件拦截: 将exe添加到白名单
echo   - 端口被占用: 关闭其他占用5000端口的程序
echo.
echo 💡 提示:
echo   - 打包过程中如果出现网络错误，请检查网络连接
echo   - 如需查看调试信息，请在打包时去掉 --noconsole 参数
echo   - 建议使用管理员权限运行此脚本
echo.
echo 按任意键退出...
pause >nul
