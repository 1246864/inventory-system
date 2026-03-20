@echo off
chcp 65001 >nul
echo ========================================
echo   进销存系统 - Windows EXE 打包工具
echo ========================================
echo.

echo [1/5] 检查Python环境...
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
echo [2/5] 检查打包工具 PyInstaller...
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
echo [3/5] 检查Web框架 Flask...
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [检测] 未找到 Flask，正在自动安装...
    pip install flask -i https://pypi.tuna.tsinghua.edu.cn/simple
    if errorlevel 1 (
        echo 错误: Flask 安装失败
        pause
        exit /b 1
    )
    echo ✓ Flask 安装完成
) else (
    echo ✓ Flask 已安装，跳过安装
)

echo.
echo [4/5] 清理旧的打包文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo ✓ 清理完成

echo.
echo [5/5] 开始打包（单文件模式）...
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
echo.
echo 按任意键退出...
pause >nul
