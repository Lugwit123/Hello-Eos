# Hello-Eos

一个**单端口的 eos 简介静态站**。

严格说这个仓库真正的用途不是"介绍 eos"，而是当 `eosr` 的一个最小可跑样本：

```cmd
eosr https://github.com/Lugwit123/Hello-Eos -- eos_intro_serve
```

clone 下来就能跑，不需要先装依赖、不需要手写 rez 元数据 —— 因为仓库自带
`999.0/package.py`。

## 跑起来

```cmd
REM 一条命令：clone（首次）+ 解析环境 + 起服务
eosr https://github.com/Lugwit123/Hello-Eos -- eos_intro_serve
```

或者已经有本地包时直接调别名：

```cmd
eosr eos_intro -- eos_intro_serve
```

打开 <http://127.0.0.1:8777/>。

### 换端口

```cmd
eosr eos_intro -- python -m http.server 9999 --directory 999.0/site
```

或者设 `EOS_INTRO_PORT` 环境变量（`serve.py` 会读）。

## 为什么只依赖标准库

`requires` 里只有 `python-3.12+<3.13`，服务用 `http.server` 写。

这是刻意的：如果它 `requires` 一堆三方包，第一次跑就得联网装几分钟，
反而看不出"clone 完就能用"这件事。

## 目录

```
999.0/
  package.py        rez 包定义（name / requires / alias）
  src/serve.py      静态服务（http.server + /health）
  site/index.html   eos 简介页（单文件，无外部依赖）
```

rez 按 **`<包名>/<版本>/package.py`** 解析，所以 `package.py` 必须在 `999.0/`
里面，不能放在仓库根。

## 端口

默认 **8777**。

挑这个数之前实测过一圈：8090 主页、8764 脚本编辑、8765 笔记本、19527 托盘
exec、8770-8773 全被别的服务占着。撞上不会报错，只会**静默连到别人的页面**
（第一次调试时就踩了：打开自己的站，标题显示的是 `l_script_editor`）。

## /health

```
GET /health  →  {"ok":true}
```

给脚本探活用，不需要解析 HTML。

## License

MIT