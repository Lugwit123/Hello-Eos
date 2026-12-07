# -*- coding: utf-8 -*-
"""eos 简介站：`eosr eos_intro -- eos_intro_serve` 一条命令起一个静态页。

这是一个**演示用的 rez 包**，用来验证 `eosr <github-url>` 这条链路：
仓库自带 `package.py`（不需要 eos 生成骨架），clone 下来就能直接解析、起服务。

设计上刻意只用标准库（`http.server`），要的依赖只有 python 本身 ——
如果它 `requires` 一堆三方包，第一次跑就得联网装，反而看不出"clone 完就能用"。
"""
name = "eos_intro"
version = "999.0"
description = "eos 简介静态站（单端口，仅标准库）"
authors = ["Lugwit Team"]

requires = ["python-3.12+<3.13"]

build_command = False
cachable = False
relocatable = False


def commands():
    env.PYTHONPATH.prepend("{root}/src")

    # 默认 8777。挑这个数之前实测过一圈：8090 主页、8764 脚本编辑、8765 笔记本、
    # 19527 托盘 exec、8770-8773 也都被别的服务占了 —— 撞上不会报错，只会静默连到
    # 别人的页面上（第一次就踩了：打开自己的站，标题显示的是 l_script_editor）。
    alias("eos_intro_serve", "python {root}/src/serve.py")