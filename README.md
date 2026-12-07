<!-- stack-readme:masthead -->
<div align="center">

<h1>stack-agy-fastlane</h1>

<p><strong>把 Antigravity 桌面端的零散检索、反复补读与串行改写收束为白名单免审并发与批量编辑；纯规则常驻（约 545 tokens），零进程开销，同时守住先看后改与最小验证底线。</strong></p>

<p><a href="#quick-start"><strong>快速开始</strong></a> &nbsp;·&nbsp; <a href="plugin/rules/AGENTS.md"><strong>核心规则文件（AGENTS.md）</strong></a></p>

<!-- stack-readme:metadata -->
<p>
  <img src="https://img.shields.io/badge/Antigravity-3776ab?style=flat-square" alt="Antigravity">
  <img src="https://img.shields.io/badge/%E7%89%88%E6%9C%AC-0.1.0-16a34a?style=flat-square" alt="版本 · 0.1.0">
</p>

</div>
<!-- stack-readme:masthead:end -->

<!-- stack-readme:hero:start -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stack-readme/hero-dark.svg">
    <img width="960" src="assets/stack-readme/hero.svg" alt="将 Antigravity 中零散串行的文件读写与审查排队转换为免审并发检索与批量编辑的对比示意图">
  </picture>
</p>
<!-- stack-readme:hero:end -->

## 使用示例

在 Antigravity 桌面版中，每多一轮 LLM 往返通常多等 10 秒以上，白名单外命令（如带 `&&`、`|`、`>` 的只读查询）与每次写文件还会触发约 2 秒安全审查。对比启用规则前后的常见操作差异：

| 场景 | 默认习惯（高延迟 / 高消耗） | 启用 `stack-agy-fastlane` 后 |
| --- | --- | --- |
| 定位代码位置 | `rg` / `find` 或 `grep ... \| head`（打破白名单触发审查，或扫出 `node_modules` 灌爆上下文） | 同轮并行多条独立免审单命令：`git grep -n`、`git ls-files`、`wc -l`；无 Git 时必带子目录或 `--exclude-dir` |
| 读取上下文 | 一次只读 30 行，缺上下文再补读；后续回合重复读同一段 | `<= 300` 行整份读；大文件先拿行号再用 `read_file(StartLine, EndLine)` 一次读足 `150–250` 行，禁止重读未改动区间 |
| 修改同一文件多处 | 分 3 次调用 `edit_file`，串行触发 3 次安全审查 | 合并进单次 `edit_file` 的 `Edits` 数组；多文件独立修改同轮并行 |
| 构建与测试 | 拆成多轮分别跑 build、lint、test，反复排队审查 | 必审命令合并为单条 `&&` 链，只跑受影响的最小测试集并开启精简输出 |
| 准确性与篇幅 | 追求快而盲猜签名、跳过测试，或末尾输出大段重复代码 | 先看后改不猜路径；改完必跑 1 条最小验证；结论先行，用户要求详述时完整展开 |

<a name="quick-start"></a>

## 快速开始

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stack-readme/quick-start-dark.svg">
    <img width="916" src="assets/stack-readme/quick-start.svg" alt="免审并发精准检索 → 一次读足批量编辑 → 最小闭环验证收口">
  </picture>
</p>

### 让 Agent 安装（推荐）

把下面这段话发给你的 Agent。

```text
请帮我安装这个项目到 Antigravity：stack-agy-fastlane。
https://github.com/hzaeonai/stack-agy-fastlane
先核对安装说明和我当前的环境，保留已有配置。安装后验证是否可用，告诉我在哪里打开或怎么调用。
```

### 手动安装与使用

运行前置条件：**Antigravity 桌面端**；规则预算校验脚本需 **Python 3.9+**（仅使用标准库，插件运行时零进程、零第三方依赖）。

1. 克隆或进入本仓库目录，执行安装脚本（将 `plugin/` 软链接到 `~/.gemini/config/plugins/stack-agy-fastlane` 并运行预算校验）：

```bash
chmod +x install.sh
./install.sh
```

看到 `已挂载插件软链接` 且 `校验通过：规则精简、预算健康。` 即表示挂载成功；同时可在 Antigravity 的 **自定义（Customizations）** 插件列表中看到 `stack-agy-fastlane`（自动热加载，无需重启）。

2. 在下一回合对话中直接发起常规开发任务即可自动生效，例如：

```text
检查当前项目的代码结构并定位核心入口
```

也可以随时修改 `plugin/rules/AGENTS.md` 微调规则（软链接挂载，改完即生效），并运行预算校验确保常驻 Token 不膨胀。

**你会得到** · 在 Antigravity 插件列表中启用 stack-agy-fastlane 后，规则自动热加载并在下一回合生效：只读查询走白名单单命令并行、大文件一次读足不重读、同文件多处改动合并为单次 Edits，且改完代码必跑一条最小验证收口。

## 常用命令

**1. 挂载插件并校验规则预算**

```sh
./install.sh
```

**2. 单独校验规则行数与估算 Token 预算**

```sh
python3 scripts/check_budget.py
```

## 使用指南

[核心规则文件（AGENTS.md）](plugin/rules/AGENTS.md) · [插件清单（plugin.json）](plugin/plugin.json) · [规则预算校验脚本](scripts/check_budget.py) · [软链接安装脚本](install.sh)
