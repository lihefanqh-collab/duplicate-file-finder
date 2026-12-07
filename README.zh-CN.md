# Duplicate File Finder

[English](README.md) · [MIT 许可证](LICENSE) · [版本记录](CHANGELOG.md)

使用文件大小与 SHA-256 哈希检测重复文件，统计可节省的空间，不自动删除任何文件。

![终端输出示意图](docs/demo.svg)

## 安装

需要 Python 3.9+，无第三方运行时依赖。

```sh
git clone https://github.com/lihefanqh-collab/duplicate-file-finder.git
cd duplicate-file-finder
python -m pip install .
```

也可在虚拟环境中通过 `python -m pip install "git+https://github.com/lihefanqh-collab/duplicate-file-finder.git"` 安装。尚未发布到 PyPI。

## 使用

```sh
duplicate-file-finder .
duplicate-file-finder . --min-size 1048576 --json
```

无需安装也可运行 `python duplicate_finder.py --help`。

## 测试

```sh
python -m unittest discover -v
```

跳过符号链接和重复硬链接 inode。统计为逻辑字节数，并非实际磁盘占用。退出码 2 表示扫描错误或输入无效。删除文件前请重新核对。

欢迎报告问题和提交改进建议。

## 0.2.0 新功能

`--exclude-dir .git --exclude-dir node_modules` 可重复指定要跳过的目录名称，对任意深度有效。拒绝符号链接扫描根目录；`--version` 显示版本号。
