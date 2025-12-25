# 设计文档

## 概述

Polymarket连接和账户管理系统是一个基于Python的应用程序，使用Polymarket官方的CLOB客户端SDK来实现与Polymarket预测市场平台的集成。系统采用模块化架构，提供API连接管理、账户信息查询、订单管理、持仓查看和市场数据获取等核心功能。

系统设计重点关注可靠性、安全性和易用性，为后续的高级交易策略功能奠定坚实基础。

## 架构

### 整体架构

```mermaid
graph TB
    A[用户界面层] --> B[业务逻辑层]
    B --> C[API客户端层]
    C --> D[Polymarket CLOB API]
    
    B --> E[配置管理]
    B --> F[错误处理]
    B --> G[日志系统]
    
    subgraph "用户界面层"
        H[Streamlit Web界面]
        I[Click CLI界面]
    end
    
    subgraph "业务逻辑层"
        J[账户管理器]
        K[订单管理器]
        L[持仓管理器]
        M[市场数据管理器]
    end
    
    subgraph "API客户端层"
        N[代理支持]
        O[连接管理]
        P[认证处理]
    end
```

### 技术栈

- **编程语言**: Python 3.8+
- **主要依赖**: 
  - `py-clob-client`: Polymarket官方Python客户端
  - `web3`: 以太坊交互
  - `pydantic`: 数据验证和设置管理
  - `loguru`: 日志记录
  - `python-dotenv`: 环境变量管理
  - `streamlit`: Web界面框架
  - `click`: 命令行界面框架
  - `requests`: HTTP客户端（支持代理）

## 组件和接口

### 1. API客户端层 (PolymarketClient)

负责与Polymarket CLOB API的直接交互，处理认证和网络通信。

```python
class PolymarketClient:
    def __init__(self, config: ClientConfig):
        """初始化客户端"""
        
    async def connect(self) -> bool:
        """建立API连接"""
        
    async def authenticate_l1(self) -> dict:
        """L1认证 - 使用私钥"""
        
    async def authenticate_l2(self, api_creds: dict) -> bool:
        """L2认证 - 使用API凭证"""
        
    def get_connection_status(self) -> ConnectionStatus:
        """获取连接状态"""
        
    async def close(self):
        """关闭连接"""
```

### 2. 账户管理器 (AccountManager)

管理用户账户信息，包括余额查询和账户状态监控。

```python
class AccountManager:
    def __init__(self, client: PolymarketClient):
        """初始化账户管理器"""
        
    async def get_account_info(self) -> AccountInfo:
        """获取账户基本信息"""
        
    async def get_balances(self) -> Dict[str, Decimal]:
        """获取账户余额"""
        
    async def get_total_portfolio_value(self) -> Decimal:
        """计算投资组合总价值"""
        
    async def refresh_account_data(self):
        """刷新账户数据"""
```

### 3. 订单管理器 (OrderManager)

处理订单相关操作，包括查询活跃订单和历史订单。

```python
class OrderManager:
    def __init__(self, client: PolymarketClient):
        """初始化订单管理器"""
        
    async def get_active_orders(self, market_id: Optional[str] = None) -> List[Order]:
        """获取活跃订单"""
        
    async def get_order_history(self, 
                               start_date: Optional[datetime] = None,
                               end_date: Optional[datetime] = None) -> List[Order]:
        """获取历史订单"""
        
    async def get_order_by_id(self, order_id: str) -> Optional[Order]:
        """根据ID获取订单详情"""
        
    def filter_orders_by_status(self, orders: List[Order], status: OrderStatus) -> List[Order]:
        """按状态筛选订单"""
```

### 4. 持仓管理器 (PositionManager)

管理用户的市场持仓信息。

```python
class PositionManager:
    def __init__(self, client: PolymarketClient):
        """初始化持仓管理器"""
        
    async def get_positions(self) -> List[Position]:
        """获取所有持仓"""
        
    async def get_position_by_market(self, market_id: str) -> Optional[Position]:
        """获取特定市场的持仓"""
        
    async def calculate_pnl(self, position: Position) -> PnLInfo:
        """计算持仓盈亏"""
        
    async def get_portfolio_summary(self) -> PortfolioSummary:
        """获取投资组合摘要"""
```

### 5. 市场数据管理器 (MarketDataManager)

获取和管理市场相关数据。

```python
class MarketDataManager:
    def __init__(self, client: PolymarketClient):
        """初始化市场数据管理器"""
        
    async def get_markets(self, limit: int = 100) -> List[Market]:
        """获取市场列表"""
        
    async def get_market_by_id(self, market_id: str) -> Optional[Market]:
        """获取特定市场信息"""
        
    async def search_markets(self, query: str) -> List[Market]:
        """搜索市场"""
        
    async def get_market_prices(self, market_id: str) -> MarketPrices:
        """获取市场价格信息"""
        
    async def get_market_orderbook(self, market_id: str) -> OrderBook:
        """获取市场订单簿"""
```

## 数据模型

### 核心数据结构

```python
@dataclass
class AccountInfo:
    address: str
    status: str
    created_at: datetime
    last_active: datetime

@dataclass
class Balance:
    token: str
    amount: Decimal
    usd_value: Optional[Decimal] = None

@dataclass
class Order:
    id: str
    market_id: str
    side: str  # "BUY" or "SELL"
    price: Decimal
    size: Decimal
    status: OrderStatus
    created_at: datetime
    filled_size: Decimal = Decimal('0')

@dataclass
class Position:
    market_id: str
    market_name: str
    token_id: str
    size: Decimal
    average_price: Decimal
    current_price: Decimal
    unrealized_pnl: Decimal
    
@dataclass
class Market:
    id: str
    question: str
    description: str
    end_date: datetime
    volume: Decimal
    liquidity: Decimal
    yes_price: Decimal
    no_price: Decimal

@dataclass
class ConnectionStatus:
    connected: bool
    authenticated: bool
    last_ping: Optional[datetime]
    error_message: Optional[str] = None
```

### 配置模型

```python
class ClientConfig(BaseSettings):
    # API配置
    api_host: str = "https://clob.polymarket.com"
    chain_id: int = 137  # Polygon mainnet
    
    # 认证配置
    private_key: str
    api_key: Optional[str] = None
    api_secret: Optional[str] = None
    api_passphrase: Optional[str] = None
    
    # 代理配置
    proxy_enabled: bool = False
    proxy_host: Optional[str] = None
    proxy_port: Optional[int] = None
    proxy_username: Optional[str] = None
    proxy_password: Optional[str] = None
    
    # 网络配置
    request_timeout: int = 30
    max_retries: int = 3
    retry_delay: float = 1.0
    
    # 界面配置
    enable_streamlit: bool = True
    streamlit_port: int = 8501
    enable_cli: bool = True
    
    # 日志配置
    log_level: str = "INFO"
    log_file: Optional[str] = None
    
    class Config:
        env_file = ".env"
```

## 错误处理

### 异常层次结构

```python
class PolymarketError(Exception):
    """基础异常类"""
    pass

class ConnectionError(PolymarketError):
    """连接相关错误"""
    pass

class AuthenticationError(PolymarketError):
    """认证相关错误"""
    pass

class APIError(PolymarketError):
    """API调用错误"""
    def __init__(self, message: str, status_code: Optional[int] = None):
        super().__init__(message)
        self.status_code = status_code

class RateLimitError(APIError):
    """速率限制错误"""
    pass

class ValidationError(PolymarketError):
    """数据验证错误"""
    pass
```

### 错误处理策略

1. **网络错误**: 自动重试机制，指数退避
2. **认证错误**: 记录详细日志，提示用户检查凭证
3. **API错误**: 根据错误码分类处理，提供用户友好的错误信息
4. **速率限制**: 实现智能等待和请求队列
5. **数据验证错误**: 详细的字段级错误信息

## 测试策略

### 单元测试

- **API客户端测试**: 模拟网络请求，测试各种响应场景
- **数据模型测试**: 验证数据序列化/反序列化
- **业务逻辑测试**: 测试各管理器的核心功能
- **配置管理测试**: 验证配置加载和验证逻辑
- **错误处理测试**: 测试各种异常情况的处理

### 集成测试

- **端到端API测试**: 使用测试网络进行真实API调用
- **认证流程测试**: 完整的L1/L2认证流程
- **数据一致性测试**: 验证不同数据源的一致性

## 正确性属性

*属性是一个特征或行为，应该在系统的所有有效执行中保持为真——本质上是关于系统应该做什么的正式陈述。属性作为人类可读规范和机器可验证正确性保证之间的桥梁。*

基于需求分析，以下属性确保系统的正确性：

### 属性 1: API连接状态一致性
*对于任何* API连接操作，连接状态报告应该准确反映实际的连接状态，当连接成功时返回true，连接失败时返回false并包含错误信息
**验证需求: Requirements 1.1, 1.2, 1.5**

### 属性 2: 认证重试机制
*对于任何* 网络中断或临时认证失败，系统应该自动重试连接，重试次数不超过配置的最大值，并在最终失败时提供详细错误信息
**验证需求: Requirements 1.4, 6.3**

### 属性 3: 账户数据完整性
*对于任何* 账户信息请求，返回的数据应该包含所有必需字段（地址、余额、状态），且USDC余额和其他代币余额的总和应该等于总资产价值
**验证需求: Requirements 2.1, 2.2, 2.3, 2.4**

### 属性 4: 数据刷新一致性
*对于任何* 数据更新操作，当底层数据发生变化时，所有相关的显示数据都应该相应更新，确保UI显示与实际数据保持一致
**验证需求: Requirements 2.5, 3.5, 4.5**

### 属性 5: 订单筛选正确性
*对于任何* 订单列表和筛选条件，筛选结果应该只包含符合指定状态的订单，且每个订单都应该包含完整的详细信息（价格、数量、状态、时间）
**验证需求: Requirements 3.1, 3.2, 3.3, 3.4**

### 属性 6: 持仓盈亏计算准确性
*对于任何* 持仓数据，盈亏计算应该基于当前价格和平均成本价格，总盈亏应该等于所有单个持仓盈亏的总和
**验证需求: Requirements 4.1, 4.2, 4.3, 4.4**

### 属性 7: 市场数据搜索一致性
*对于任何* 市场搜索查询，搜索结果应该只包含与查询条件匹配的市场，且每个市场都应该包含完整的详细信息（价格、交易量、流动性）
**验证需求: Requirements 5.1, 5.2, 5.3, 5.4**

### 属性 8: 日志记录完整性
*对于任何* API调用，无论成功或失败，都应该生成相应的日志记录，包含请求详情、响应状态和时间戳
**验证需求: Requirements 6.1, 6.2**

### 属性 9: 速率限制遵守
*对于任何* 时间窗口内的API调用，调用频率不应该超过配置的速率限制，系统应该自动控制请求频率以避免被限制
**验证需求: Requirements 6.4**

### 属性 10: 配置验证完整性
*对于任何* 配置参数，系统应该验证其有效性，拒绝无效配置并提供清晰的错误信息，有效配置应该能够成功加载和应用
**验证需求: Requirements 7.1, 7.2, 7.3, 7.4, 7.5**

## 测试策略

### 双重测试方法

- **单元测试**: 验证特定示例、边缘情况和错误条件
- **属性测试**: 验证所有输入的通用属性
- 两者互补且都是全面覆盖所必需的

### 单元测试重点

- **API客户端测试**: 模拟网络请求，测试各种响应场景
- **数据模型测试**: 验证数据序列化/反序列化
- **业务逻辑测试**: 测试各管理器的核心功能
- **配置管理测试**: 验证配置加载和验证逻辑
- **错误处理测试**: 测试各种异常情况的处理

### 集成测试

- **端到端API测试**: 使用测试网络进行真实API调用
- **认证流程测试**: 完整的L1/L2认证流程
- **数据一致性测试**: 验证不同数据源的一致性

### 属性测试配置

使用Hypothesis库进行属性测试，最小100次迭代：
- 每个属性测试必须引用设计文档中的属性
- 标签格式: **Feature: polymarket-trading-system, Property {number}: {property_text}**