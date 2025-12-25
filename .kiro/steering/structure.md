# 项目结构

## 目录布局

```
aceinthehole/
├── .kiro/                          # Kiro IDE 配置
│   ├── specs/                      # 功能规格说明
│   └── steering/                   # AI助手指导规则
├── src/                            # 源代码
│   └── aceinthehole/              # 主包
│       ├── __init__.py
│       ├── client/                 # API客户端层
│       │   ├── __init__.py
│       │   ├── polymarket_client.py
│       │   └── exceptions.py
│       ├── managers/               # 业务逻辑管理器
│       │   ├── __init__.py
│       │   ├── account.py
│       │   ├── orders.py
│       │   ├── positions.py
│       │   └── market_data.py
│       ├── models/                 # 数据模型和架构
│       │   ├── __init__.py
│       │   ├── config.py
│       │   ├── account.py
│       │   ├── orders.py
│       │   ├── positions.py
│       │   └── market.py
│       ├── utils/                  # 工具函数
│       │   ├── __init__.py
│       │   ├── logging.py
│       │   ├── rate_limiter.py
│       │   └── retry.py
│       ├── cli/                    # 命令行界面
│       │   ├── __init__.py
│       │   ├── main.py
│       │   └── commands/
│       │       ├── __init__.py
│       │       ├── account.py
│       │       ├── orders.py
│       │       └── market.py
│       ├── web/                    # Streamlit网页界面
│       │   ├── __init__.py
│       │   ├── app.py
│       │   └── pages/
│       │       ├── __init__.py
│       │       ├── dashboard.py
│       │       ├── account.py
│       │       ├── orders.py
│       │       └── positions.py
│       └── trading_system.py       # 主系统协调器
├── tests/                          # 测试套件
│   ├── __init__.py
│   ├── conftest.py                # Pytest配置和fixtures
│   ├── unit/                      # 单元测试
│   │   ├── test_client.py
│   │   ├── test_managers.py
│   │   └── test_models.py
│   ├── integration/               # 集成测试
│   │   ├── test_api_integration.py
│   │   └── test_end_to_end.py
│   └── property/                  # 属性测试
│       ├── test_properties.py
│       └── test_invariants.py
├── config/                        # 配置模板
│   ├── .env.example
│   └── config.toml.example
├── docs/                          # 文档
│   ├── README.md
│   ├── api.md
│   └── deployment.md
├── main.py                        # 入口脚本
├── pyproject.toml                 # 项目配置
├── .python-version               # Python版本规范
├── .gitignore                    # Git忽略规则
└── README.md                     # 项目概述
```

## 关键约定

### 导入组织
```python
# 标准库导入
import asyncio
from typing import Optional, Dict, List

# 第三方库导入
from pydantic import BaseModel
from loguru import logger

# 本地导入
from aceinthehole.models.config import ClientConfig
from aceinthehole.client.exceptions import PolymarketError
```

### 模块命名
- **管理器**: 以`Manager`结尾的业务逻辑类 (例如: `AccountManager`)
- **模型**: 使用描述性名词的数据类 (例如: `AccountInfo`, `OrderStatus`)
- **异常**: 以`Error`结尾的错误类 (例如: `ConnectionError`, `APIError`)
- **工具**: 按用途分组的工具函数 (例如: `logging.py`, `retry.py`)

### 文件组织规则

1. **单一职责**: 每个模块处理一个特定领域
2. **分层架构**: 客户端、管理器、模型和UI之间的清晰分离
3. **测试镜像**: 测试结构镜像源代码结构
4. **配置分离**: 所有配置文件在专用目录中

### 包结构指南

- **src/aceinthehole/**: 主应用代码，模块分离清晰
- **tests/**: 全面的测试套件，包含单元、集成和属性测试
- **config/**: 模板配置文件，便于设置
- **docs/**: 用户和开发者文档

### 入口点

- **main.py**: 简单脚本入口点，用于快速执行
- **CLI**: `uv run python -m aceinthehole` 用于命令行操作
- **Web**: `uv run streamlit run src/aceinthehole/web/app.py` 用于网页界面
- **包**: `from aceinthehole import TradingSystem` 用于编程使用

### 配置管理

- **环境变量**: 敏感数据 (API密钥、私钥)
- **配置文件**: 应用设置和偏好
- **代码默认值**: 开发的合理默认值
- **验证**: Pydantic模型确保配置正确性