# 打包说明 / Packaging — memory-vault（本地第二大脑）

## 普通用户：直接下载使用（推荐）
1. 打开本仓库右侧 **Releases**，下载对应系统的文件：
   - Windows：`memory-vault-windows.exe`，双击运行（命令行工具会打开窗口显示用法；带参数时在终端运行 `memory-vault-windows.exe --help`）
   - macOS：`memory-vault-macos`，首次打开若提示未验证开发者，右键 → 打开
   - Linux：`memory-vault-linux`，先 `chmod +x memory-vault-linux` 再运行
2. 无需安装 Python，无需联网（工具本身零依赖、本地运行）。

> 若 Releases 暂无文件，说明维护者还没打 tag 发布；可用下面的源码一键启动，或等自动打包完成。

## 源码一键启动（已装 Python 3.10+）
- Windows：双击 `start-windows.bat`（可把要处理的文件拖到它上面）
- macOS：双击 `start-mac.command`
- Linux：`./start-linux.sh`
- 命令行：`PYTHONPATH=src python -m memory_vault --help`

## 维护者：自动打包发布
推一个版本 tag 即自动打包三系统并发布到 Releases：
```bash
git tag v0.3.0 && git push origin v0.3.0
```
GitHub Actions（`.github/workflows/build-release.yml`）会在 Windows/macOS/Linux 上用 PyInstaller 打单文件，
产物 `memory-vault-windows.exe` / `memory-vault-macos` / `memory-vault-linux` 自动上传到该 tag 的 Release。
也可手动触发：仓库 Actions 页 → Build downloadable binaries → Run workflow（只产 artifact，不发 Release）。

## 本地手动打包
```bash
pip install pyinstaller
pyinstaller --onefile --name memory-vault --paths src pack_entry.py
# 产物在 dist/ 下
```

## 图形窗口

- 双击 exe（无参数）打开简约窗口（白底、浅灰侧边栏、灰色胶囊按钮，深色跟随系统）：打开即自动检测本机已有记忆库并显示统计，无库一键初始化；一键导入 txt/md（文件/文件夹/路径）、新增笔记、搜索、带出处问答；10 种语言（阿拉伯语 RTL）。Windows 打包带 `--windowed --icon assets/icon.ico`，无黑框。旧 tkinter 窗口保留：加 `--tk`。
- 在线更新：窗口打开时自动查本项目 GitHub Releases，有新版横幅提示、一键下载对应系统包到「下载」文件夹（不静默替换正在运行的程序）；侧边栏可手动检查，离线不影响打开。命令行 `memory-vault update`（`--check` 只检查）。
- 打包流水线发布前自动跑 `--self-test`（页面渲染+状态接口，临时记忆库），失败不发布。
- 带参数运行（如 `memory-vault-windows.exe --help`）仍走原命令行，输出显示在控制台。
- 源码：双击 `start-windows.bat` / `start-mac.command` 或 `./start-linux.sh` 打开窗口；加参数则走命令行。
