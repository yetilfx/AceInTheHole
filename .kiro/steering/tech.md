# 技术栈

## 核心技术

- **Python 3.13**: 主要编程语言
- **py-clob-client**: Polymarket官方Python SDK，用于CLOB API集成
- **web3**: 以太坊区块链交互库
- **pydantic**: 数据验证和设置管理，具有类型安全性
- **loguru**: 高级日志记录，支持结构化输出和过滤

## Web框架和UI

- **Streamlit**: 基于Web的仪表板和用户界面
- **Click**: CLI工具的命令行界面框架

## 网络和HTTP

- **requests**: HTTP客户端库，支持代理以实现全球连接
- **aiohttp**: 用于并发API操作的异步HTTP客户端
- **websockets**: 实时市场数据流 (使用 `websockets.asyncio.client` 和 `websockets.asyncio.server` 避免弃用警告)

## 开发工具

- **pytest**: 测试框架，支持fixtures和参数化
- **hypothesis**: 基于属性的测试，用于全面验证
- **black**: 代码格式化，保持一致的风格
- **mypy**: 静态类型检查

## 配置和环境

- **python-dotenv**: 环境变量管理
- **toml**: 配置文件解析 (pyproject.toml)
- **uv**: 现代Python包管理器和项目管理工具

## 常用命令

### 开发环境设置
```bash
# 使用uv创建项目和虚拟环境
uv init
uv venv

# 激活虚拟环境
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# 安装项目依赖
uv pip install -e .

# 安装开发依赖
uv add --dev pytest hypothesis black mypy

# 或者使用uv pip安装开发依赖
uv pip install pytest hypothesis black mypy
```

### 测试
```bash
# 运行所有测试
uv run pytest

# 运行覆盖率测试
uv run pytest --cov=src

# 仅运行属性测试
uv run pytest -m property

# 运行特定测试文件
uv run pytest tests/test_client.py
```

### 代码质量
```bash
# 格式化代码
uv run black src/ tests/

# 类型检查
uv run mypy src/

# 代码检查
uv run flake8 src/ tests/
```

### 运行应用程序
```bash
# CLI界面
uv run python -m aceinthehole --help
uv run python -m aceinthehole account info
uv run python -m aceinthehole orders list

# Web界面
uv run streamlit run src/aceinthehole/web/app.py

# 或者激活虚拟环境后直接运行
python -m aceinthehole --help
streamlit run src/aceinthehole/web/app.py
```

## 架构模式

- **模块化设计**: 为账户、订单、持仓和市场数据分别设置管理器
- **异步/等待**: 用于API操作和实时更新的非阻塞I/O
- **配置驱动**: 基于环境的配置，带有验证
- **错误优先设计**: 全面的异常处理和重试机制
- **代理支持**: 内置代理配置，实现全球可访问性