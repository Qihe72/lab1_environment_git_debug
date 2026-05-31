# Lab 1：环境、Git 与 Debug

> **上课周次**：Week 1 之后
> **设计者**：课程团队
> **状态**：v1.1（新增 UV 环境管理 + 安装链接）

---

## 实验目标

完成本实验后，你将能够：

1. 安装并使用 UV 作为 Python 环境管理器
2. 使用 UV 创建隔离的开发环境，熟练安装第三方包
3. 配置 Git 并使用基本版本控制操作
4. 读懂 Python 错误信息，独立排查常见错误

---

## 背景知识

### 什么是 UV？

UV 是一个极速的 Python 包和环境管理器，由 Astral 开发。相比 pip/conda，UV 的速度可以快 **10-100 倍**。

- **环境隔离**：每个项目可以有自己的依赖，互不干扰
- **极速安装**：用 Rust 编写，比 pip 快很多
- **统一工具**：同时管理 Python 版本和包

### 什么是 Git？

Git 是一个**版本控制工具**，记录你每一次代码的修改。好处：
- 不用担心"改坏了找不回来"
- 可以多人协作
- 可以追溯每一次修改

### 什么是 VSCode？

VSCode（Visual Studio Code）是微软出品的轻量级代码编辑器，支持 Python 开发：

- **轻量快速**：启动快、占用空间小
- **插件丰富**：安装 Python 插件后即可开发
- **免费开源**：完全免费，社区活跃
- **跨平台**：Windows / Mac / Linux 都能用

> 📎 VSCode 下载：https://code.visualstudio.com/

### 其他选择：PyCharm

如果你更喜欢专业的 IDE，PyCharm 也是不错的选择：

- **功能全面**：代码补全、调试、Git 集成开箱即用
- **调试强大**：专业的断点调试体验
- **两个版本**：Community（免费）/ Professional（付费）
- **对学生免费**：教育邮箱可以申请 JetBrains 全家桶授权

> 📎 PyCharm 下载：https://www.jetbrains.com/pycharm/download/

---

## 第一部分：安装 UV（利用Powershell）

> UV 将作为本课程的统一环境管理工具。请先安装 UV，再用它来管理 Python 环境。

### 1.1 下载安装

**Mac / Linux**（推荐，一键安装）：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows**：

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```


### 1.2 验证安装

```bash
uv --version
```

如果显示类似 `uv 0.5.x`，说明安装成功（截图1）。

**⚠️ 如果提示 `'uv' 不是内部或外部命令`（Windows）或 `command not found`（Mac/Linux）**
这通常意味着 UV 已安装，但安装目录没有被加入系统的 `PATH` 环境变量。请按以下步骤排查：

1. **先尝试最简单的办法**：关闭当前终端（或 VSCode），重新打开一个新终端，再次运行 `uv --version`。UV 安装脚本一般会自动配置 PATH，但需要重启终端才能生效。

2. **如果重启后仍然无效**，请手动查找 `uv.exe` 的实际位置（以 Windows 为例）：
   ```powershell
   Get-ChildItem -Path $env:USERPROFILE -Recurse -Filter "uv.exe" -ErrorAction SilentContinue | Select-Object FullName
   ```
   通常它会位于 `C:\Users\你的用户名\.local\bin\uv.exe`。请记下这个路径（例如 `C:\Users\zsuser\.local\bin`）。

3. **将该目录永久添加到用户 PATH**：
   在 PowerShell 中执行以下命令（请将路径替换为你找到的实际路径）：
   ```powershell
   [Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\Users\你的用户名\.local\bin", "User")
   ```
   执行完毕后，**关闭当前终端并重新打开**，再运行 `uv --version` 即可生效。

    如果你希望在**当前终端窗口立即生效**（不重启），可以再执行一条命令：
    ```powershell
    $env:Path += ";C:\Users\你的用户名\.local\bin"
    ```

4. **如果上述步骤均无效**，请尝试使用 Python 直接运行 UV（前提是 Python 已安装）：
   ```bash
   python -m uv --version
   ```
   若显示版本号，说明 UV 已安装但 `uv` 命令未正确链接。建议卸载后重新安装 UV（重新运行安装脚本）。

> 📎 参考链接：
> - UV 官网：https://astral.sh/uv
> - UV GitHub：https://github.com/astral-sh/uv

---

## 第二部分：用 UV 管理 Python 环境

### 2.1 创建虚拟环境

进入你的项目目录，创建一个新的虚拟环境：

```bash
# 创建虚拟环境（会自动安装指定版本的 Python）（其中“myenv”是你们虚拟环境的名字）
uv venv myenv --python 3.11

# 激活虚拟环境
# Mac / Linux:
source myenv/bin/activate

# Windows:
myenv\Scripts\activate
```

激活后，终端会显示 `(myenv)` 前缀，表示你在虚拟环境里。（截图2）

### 2.2 安装包

```bash
# 安装单个包
uv pip install numpy

# 安装多个包
uv pip install numpy pandas matplotlib
```
检查uv中已经安装的包（截图3）
```bash
uv pip list
```

 **如果 UV 命令找不到或虚拟环境创建失败**：
 1. 先关闭 VSCode，重新打开（让环境变量刷新）。
 2. 若仍然失败，请检查 UV 是否已正确安装（`uv --version`），如未安装则回到 [1.1 安装 UV](#11-安装-uv) 重新安装。
 3. 确认安装后，重新执行 `uv venv myenv --python 3.11`。如果之前创建过错误的环境，可以先删除 `myenv` 文件夹再试。

 删除 `myenv` 文件夹的具体命令：
 - **Windows（CMD）**：`rmdir /s /q myenv`
 - **Windows（PowerShell）**：`Remove-Item -Recurse -Force myenv`
 - **Mac / Linux**：`rm -rf myenv`

 删除完成后，重新执行 `uv venv myenv --python 3.11` 即可。

> 📎 参考链接：
> - UV 官方文档：https://docs.astral.sh/uv/

---

## 第三部分：安装 Git

Git 是课程代码管理的工具，必须安装。有了git，就可以实现代码的版本管理和选择性回退。

### 3.1 安装 Git

| 系统 | 安装方式 |
|------|---------|
| **Windows** | 官网下载：[git-scm.com/download/win](https://git-scm.com/download/win) <br> 清华镜像源（推荐）：[mirrors.tuna.tsinghua.edu.cn/github-release/git-for-windows/git/](https://mirrors.tuna.tsinghua.edu.cn/github-release/git-for-windows/git/)（点击选择`Git for Windows v2.54.8.windows.1/`，然后选择最新的 `Git-<version>-64-bit.exe`） |
| **Mac** | 方法1（Apple 提供）：`xcode-select --install` <br> 方法2
| **Linux** | Ubuntu/Debian：`sudo apt install git` <br> CentOS/RHEL：`sudo yum install git`（或 `sudo dnf install git`） |

>  **安装小贴士（Windows）**：
> 运行安装程序后，一路点击 `Next`，直到最后一步。安装完成后可能会弹出个网页文档，直接关闭即可，当然也可以在Finish之前把取消勾选 `View Release Notes`，这样就不会弹出了 。

### 3.2 验证安装
安装完成后，要重启终端（或 VSCode），然后执行以下命令验证 Git 是否安装成功：
```bash
git --version
```

如果显示类似 `git version 2.x.x`，说明安装成功（截图4）。

### 3.3 配置用户信息

安装完成后，配置你的身份信息（截图5）：

```bash
#”你的名字“部分用自己的英文名字，例如：zhangsan
git config --global user.name "你的名字"
#邮箱随便写
git config --global user.email "your@email.com"
```

> 📎 参考链接：
> - B站 Git 教程：https://www.bilibili.com/video/BV1Hkr7YYEh8?buvid=XUCC420C8CBC13565C3545AF18B44E8A86AD6&from_spmid=search.search-result.0.0&is_story_h5=false&mid=Sc3qHx1eaEqADlErRMiObg%3D%3D&plat_id=116&share_from=ugc&share_medium=android&share_plat=android&share_session_id=1c77971e-cd30-4cfc-b0b2-1a703141bde6&share_source=WEIXIN&share_tag=s_i&spmid=united.player-video-detail.0.0&timestamp=1768809456&unique_k=TjYx3L2&up_id=337242418&vd_source=8833372a0ad8f6b9cd2a306e716ca77a

## 第四部分：Git 基础操作

Git 工具可以可视化操作，也可以在命令行操作。以下是常用的 Git 命令及 VSCode 图形化对应方法。

### 4.1 初始化 Git 仓库

在开始使用 Git 进行版本控制之前，需要先在项目目录中初始化一个 Git 仓库。打开终端，进入你的项目文件夹，执行：

```bash
git init
```

执行后，会在当前目录下创建一个隐藏的 `.git` 文件夹，表示该目录已被 Git 管理。你可以用 `git status` 查看状态（如果目录里已有文件，可能会显示 `Untracked files`）。**只需初始化一次**，后续操作不需要重复执行。

🖱️ **VSCode 图形化操作（备选）**
打开 VSCode 左侧的「源代码管理」图标（三个分支形状）：

- **Changes（更改）**：显示已修改但未 `git add` 的文件。点击文件旁的 `+` 号，即可将其添加到暂存区（相当于 `git add`），；点击撤销箭头可放弃修改（相当于 `git restore`）。![UV截图](image/9.png)
- **Staged Changes（暂存的更改）**：显示已 `add` 但未 `commit` 的文件。点击文件旁的 `-` 号可移回 Changes（相当于 `git restore --staged`）。![UV截图](image/10.png)
- 在 Staged Changes 区域上方输入提交信息，点击 `✓` 即可提交（相当于 `git commit -m "..."`）。![UV截图](image/11.png)

下面以命令行演示，你可以对照理解。

### 4.2 查看 git 状态

```bash
git status
```

`git status` 会告诉你当前仓库的“改动情况”，常见输出包含下面几类：

- `On branch main`：当前所在分支名（可能是 `master` 或 `main`）。
- `Changes not staged for commit`：已修改但还没 `git add` 的文件。
- `Changes to be committed`：已经 `git add`，等待提交的文件。
- `Untracked files`：新建但还没被 Git 跟踪的文件。
- `nothing to commit, working tree clean`：没有任何改动。

示例（仅供理解，不用完全一致）：

```text
On branch main
Changes not staged for commit:
    modified:   task1_env_check.py

Untracked files:
    test1.py

no changes added to commit (use "git add" and/or "git commit -a")
```

### 4.3 撤销工作区的修改（还没 add 之前）（截图6、7）

你需要的操作是：对文件 `task1_env_check.py` 进行随意添加注释的修改后，执行 `git status` 显示文件状态为 "modified"并一般标识为红色（截图6），效果如下图所示，然后执行以下命令，再次执行 `git status`，文件会不再出现在列表中，并显示 `nothing to commit, working tree clean`（截图7）。![UV截图](image/13.png)

```bash
# 撤销工作区的修改
git restore task1_env_check.py
```

 ⚠️ **如果执行 `git restore` 时提示路径错误**（）：
 在 VSCode 左侧文件列表中，**右键点击 `task1_env_check.py`** → 选择 `Copy Relative Path（复制相对路径）`，然后直接执行：
 ```bash
 git restore “复制的相对路径”
 ```
 或者先 `cd` 到该文件所在父文件夹位置，再重新执行 `git restore 文件` 命令。（操作情况大概如下图所示）![UV截图](image/15.png)

### 4.4 添加文件到暂存区（截图8）

这里你需要的截图是：对 `task1_env_check.py` 进行添加注释的修改（随便添加），然后按照下面的操作，最后利用 `git status` 显示文件状态为 `new file` 或出现在 `Changes to be committed` 中并一般标识为绿色（截图8）。效果大概如下图所示：![UV截图](image/17.png)

```bash
# 两个命令选其一
git add task1_env_check.py   # 添加单个文件
git add .                    # 添加所有文件（会把所有改动都加入暂存区）
```

 ⚠️ **如果执行 `git add task1_env_check.py` 时提示路径错误**：
 在 VSCode 左侧文件列表中，**右键点击 `task1_env_check.py`** → 选择 `Copy Relative Path`，然后直接执行：
 ```bash
 git add 复制的相对路径
 ```
 或者先 `cd` 到该文件所在父文件夹位置，再重新执行 `git add 文件` 命令。

### 4.5 提交（记录本次修改）

```bash
git commit -m "feat: 完成 Lab 1 环境配置"
```

⚠️ **无论命令行还是 VSCode 图形界面，提交时都必须填写提交信息**。否则提交会被拒绝，提示 `Aborting commit due to empty commit message`。

### 4.6 查看提交历史（截图9）

```bash
git log
```
效果如下![UV截图](image/18.png)

---

## 第五部分：Python 调试技能

### 5.1 三种错误类型

| 错误类型 | 说明 | 例子 |
|---------|------|------|
| **语法错误**（SyntaxError） | 代码写错了，Python 不认识 | 少个括号、拼错单词 |
| **运行时错误**（RuntimeError） | 运行到一半崩了 | 除零、文件不存在 |
| **逻辑错误**（Logic Error） | 程序能跑，但结果不对 | 算错了、循环条件写反了 |

### 5.2 读懂 SyntaxError
执行下面操作，终端进行截图（截图10）
```python
# ❌ 错误代码
print("Hello)

# 报错信息：
# SyntaxError: EOL while scanning string literal
# 意思是：字符串没有正常结束（少了右引号）
```

**如何修复**：仔细检查引号、括号是否配对。

### 5.3 读懂常见运行时错误
依次在终端执行下面操作，终端进行截图（截图11）
```python
# 除零错误
x = 10 / 0
# ZeroDivisionError: division by zero

# 变量未定义
print(y)
# NameError: name 'y' is not defined

# 索引越界
a = [1, 2, 3]
print(a[10])
# IndexError: list index out of range

# 类型不匹配
x = "hello" + 123
# TypeError: can only concatenate str (not "int") to str
```

### 5.4 使用 print 辅助调试(截图12)
新建一个脚本文件`test1.py`，在下面的代码中，在 `divide(10, 0)` 这一行打断点（也就是在这一行前面点击行号），然后运行调试(Debug)模式，观察变量 a 和 b 的值，看看哪里出了问题。
```python
def divide(a, b):
    print(f"开始计算: a={a}, b={b}")  # 打印中间变量
    result = a / b
    print(f"结果: {result}")
    return result

divide(10, 2)
divide(10, 0)  # 在这里打断点，看哪一步出了问题
```

### 5.5 使用 try/except 捕获异常(截图13)
新建一个脚本文件`test2.py`，在下面的代码中，使用 以下代码捕获除零错误，并输出的定义好的错误提示信息。
```python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("除数不能为零！")
```

---

## 第六部分：实验任务

### 任务 1：环境验证（必须完成）

1. 用 UV 创建虚拟环境并激活
2. 安装 `requests` 包：`uv pip install requests`
3. 编写脚本 `task1_env_check.py`，输出：

```
UV 版本: 0.5.x
Python 版本: 3.11.x
requests 库已安装: True
学号: 2021001234
姓名: 张三
1+2+...+100 = 5050
```
⚠️姓名学号要改成你自己的名字与学号（截图14）
### 任务 2：Git 提交练习（必须完成）

1. 将 `lab1_task1_env_check.py` 提交到你的 Git 仓库
2. 修改脚本（例如把 100 改成 200），再次提交
3. 用 `git log` 查看提交历史，确认两次提交都存在（截图15）

**提交信息格式**：

```
feat: 完成 Lab 1 任务1 - 环境验证脚本
```

### 任务 3：调试练习（选做）

以下代码都有错误，阅读报错信息后修复，并新建保存到 `lab1_task3_fixed.py`：（截图16）

**题 1**：

```python
message = 'Hello, World!"
print(message)
```

**题 2**：

```python
x = 10
y = 0
result = x / y
print(f"{x} / {y} = {result}")
```

**题 3**：

```python
numbers = [1, 2, 3, 4, 5]
for i in range(8):
    print(numbers[i])
```

---

## 验收标准

| 任务 | 完成条件 |
|------|---------|
| 任务 1 | 脚本能运行，UV/Python 版本正确，requests 已安装 |
| 任务 2 | Git 提交记录中有两次提交，第二次的 `1+...+200 = 20100` |
| 任务 3 | 三个错误全部修复，脚本能正常运行 |

---

## 思考题

1. UV 相比 pip 有什么优势？为什么本课程选择 UV 作为环境管理器？
2. `git commit` 和 `git add` 的区别是什么？能否不 add 就 commit？
3. `try/except` 和 `if/else` 都能处理错误情况，它们有什么区别？

---

## 常见问题

**Q：git clone 提示权限错误**
A：确认仓库地址正确。如果是私有仓库，需要在 Gitea 网页上生成个人访问令牌（Personal Access Token），然后用以下方式克隆：

```bash
git clone https://你的用户名:你的token@gitea.ffolab.top:3000/用户名/仓库名.git
```

**Q：uv 命令找不到**
A：重启终端，或者检查 UV 是否安装成功。如果是用 pip 安装的，尝试 `python -m uv --version`。

**Q：虚拟环境激活失败（Windows）**
A：确保在 PowerShell 或 CMD 中运行。如果提示执行策略错误，运行：`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**Q：我可以用 VSCode 左侧的按钮代替 Git 命令吗？**
A：完全可以。VSCode 的源代码管理面板已经封装了最常用的 `add`、`commit`、`restore`、`pull`、`push` 等操作。但本实验要求截图命令行输出（如 `git status`、`git log`），所以你需要同时熟悉命令行。图形化操作可以作为日常开发的辅助。

---

## 参考链接汇总

| 工具 | 链接 |
|------|------|
| UV 官网 | https://astral.sh/uv |
| UV 文档 | https://docs.astral.sh/uv/ |
| Git 官网 | https://git-scm.com |
| Git 教程（廖雪峰） | https://www.liaoxuefeng.com/wiki/896043488029600 |
| VSCode 下载 | https://code.visualstudio.com/ |
| PyCharm 下载 | https://www.jetbrains.com/pycharm/download/ |
| Python 官网 | https://python.org |

---

*有任何问题，请在课程群里提问或找助教。*
