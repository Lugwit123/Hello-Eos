# Hello-Eos

一个**普通 git 仓库**：单端口的 eos 简介静态站。

这个仓库的用途是验证 eos 的「git 库 → rez 包」自动转换 —— 它**故意不带**
`package.py`，让你能看清转换过程。

## 直接跑

```cmd
eosr https://github.com/Lugwit123/Hello-Eos -- Hello_Eos_run
```

eos 会：

```
[eos] git: cloning https://github.com/Lugwit123/Hello-Eos.git
[eos] git: `Hello_Eos` 是普通 git 库，已转成 999.0/package.py，入口脚本 `serve.py`
[eos] git: `Hello_Eos` 已就绪
eos intro -> http://127.0.0.1:8777/
```

打开 <http://127.0.0.1:8777/>。

## 仓库结构

```
serve.py         静态服务（http.server + /health，仅标准库）
site/index.html  eos 简介页（单文件，无外部依赖）
README.md
```

**没有** `package.py`、`pyproject.toml`、`requirements.txt`。

## eos 做了什么

clone 到源码货架后，发现没有 `package.py`，于是生成
`Hello_Eos/999.0/package.py`：

```python
name = "Hello_Eos"          # 必须与目录名一致，rez 按目录解析
version = "999.0"
requires = ["python-3.12+<3.13"]

def commands():
    env.PYTHONPATH.prepend("{root}")
    env.PYTHONPATH.prepend("{root}/src")
    alias("Hello_Eos_run", "python {root}/serve.py")   # 入口自动探测
```

入口探测的优先级：`main.py` > `app.py` > `server.py` > `serve.py` > 根目录唯一的 `.py`。
`setup.py` / `test*.py` / `conftest.py` 会被跳过。

生成后可以手改 —— 改完即生效，不用 rebuild（999.0 源码即环境）。

## 换端口

```cmd
eosr https://github.com/Lugwit123/Hello-Eos -- python {root}/serve.py --port 9000
```

或设环境变量 `EOS_INTRO_PORT`。

默认 **8777**：8090 主页、8764 脚本编辑、8765 笔记本、19527 托盘 exec、
8770-8773 全被别的服务占着。撞上不会报错，只会**静默连到别人的页面**。

## /health

```
GET /health  →  {"ok":true}
```

## 手动起服务（不用 eos）

```cmd
python serve.py --port 8777
```

只需要 Python 3.10+，没有任何第三方依赖。

## License

MIT