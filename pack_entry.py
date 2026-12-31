"""打包入口：双击（无参数）打开图形窗口；带参数走原命令行。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))


def _attach_console():
    """Windows 无黑框 exe 带参数运行时，临时打开控制台显示命令行输出。"""
    if not sys.platform.startswith("win"):
        return
    try:
        sys.stdout.write("")
        return  # 已有可用控制台
    except Exception:
        pass
    try:
        import ctypes
        ctypes.windll.kernel32.AllocConsole()
        sys.stdout = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stderr = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stdin = open("CONIN$", "r", encoding="utf-8", errors="replace")
    except Exception:
        pass


def main():
    args = sys.argv[1:]
    if args == ["--self-test"]:
        from memory_vault.webui import self_test
        return self_test()
    if args == ["--tk"]:
        from memory_vault.gui import main as gui_main
        return gui_main()
    if not args or args == ["--gui"]:
        # Clean minimal window (web UI in an app-mode window); no crash:
        # windowed exes may have stdout/stderr = None.
        for name in ("stdout", "stderr", "stdin"):
            if getattr(sys, name) is None:
                setattr(sys, name, open(os.devnull, "w" if name != "stdin" else "r"))
        try:
            from memory_vault.webui import main as web_main
            return web_main()
        except Exception:
            import traceback
            try:
                log = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),
                                   "memory_vault.log")
                with open(log, "a", encoding="utf-8") as f:
                    f.write(traceback.format_exc())
            except Exception:
                pass
            from memory_vault.gui import main as gui_main
            return gui_main()
    _attach_console()
    from memory_vault.cli import main as cli_main
    return cli_main(args)


if __name__ == "__main__":
    raise SystemExit(main())
