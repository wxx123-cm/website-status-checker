# Website Status Checker

一个简单的网站状态检查工具。批量访问一组网址，输出每个站点的状态码和响应时间，适合巡检自己部署的几个站点是否正常。

## 功能

- 一次检查多个网址
- 支持从文本文件读取网址列表
- 显示 HTTP 状态码和响应耗时
- 支持 JSON 输出，方便接脚本处理
- 全部正常时退出码为 0，有异常时为 1，可用于定时任务判断

## 使用方法

只需要 Python 3.10 或更高版本，无第三方依赖。

直接传网址：

```bash
python status_checker.py example.com https://www.python.org
```

从文件读取（参考 `urls.example.txt`，一行一个网址）：

```bash
python status_checker.py --file urls.example.txt
```

输出示例：

```text
[OK  ] 200    123 ms  https://example.com
[FAIL] 502     50 ms  https://example.org  (Bad Gateway)

共 2 个，正常 1 个，异常 1 个
```

其他选项：

```bash
python status_checker.py --timeout 5 --json example.com
```

## 运行测试

```bash
python -m unittest
```
