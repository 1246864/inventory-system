@echo off
chcp 65001 >nul
echo ========================================
echo   进销存系统 - Windows EXE 打包工具
echo ========================================
echo.

echo [1/3] 检查依赖...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python，请先安装 Python 3.6+
    pause
    exit /b 1
)

echo [2/3] 安装/更新依赖包...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if errorlevel 1 (
    echo 错误: 依赖包安装失败
    pause
    exit /b 1
)

echo.
echo [3/3] 开始打包（单文件模式）...
echo 这可能需要几分钟时间，请耐心等待...
echo.

pyinstaller --clean build.spec

if errorlevel 1 (
    echo.
    echo 错误: 打包失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo   打包完成！
echo ========================================
echo.
echo 可执行文件位置: dist\进销存系统.exe
echo.
echo 使用说明:
echo 1. 将 dist 文件夹中的「进销存系统.exe」复制到任意位置
echo 2. 双击运行即可，无需安装 Python 环境
echo 3. 数据库文件 inventory.db 会自动生成在 exe 同级目录
echo 4. 如需查看调试信息，请修改 build.spec 中的 console=True 后重新打包
echo.
pause