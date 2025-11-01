# QE Helper - Excel问答处理系统

一个基于FastAPI和Vue的Excel问答处理系统，可以自动解析Excel文件中的问题，生成答案并填入到Excel中，同时保持原有格式不变。

## 功能特性

1. **Excel上传与解析**
   - 支持上传Excel文件（.xlsx, .xls）
   - 自动解析Sheet和列信息
   - 支持多Sheet处理

2. **灵活的配置**
   - 用户可选择需要处理的Sheet
   - 自定义Score列和答案列
   - 支持跨多列的问题（如A到F列为一个问题）

3. **答案生成与填入**
   - 自动生成答案和分数（可集成已有答案生成服务）
   - 高亮显示填入的Score和答案单元格
   - 完全保留原有Excel格式和样式

4. **异步处理**
   - 使用Celery实现异步任务处理
   - 实时查询任务状态
   - 支持大文件处理

5. **数据持久化**
   - 保存用户填写的信息
   - 保存Excel文件到数据库
   - 记录完整的操作日志

6. **日志系统**
   - 文件日志和数据库日志双记录
   - 支持不同级别的日志记录

## 技术栈

### 后端
- **FastAPI**: 现代、快速的Web框架
- **SQLAlchemy**: ORM框架
- **Celery**: 异步任务队列
- **Redis**: Celery的消息代理
- **openpyxl**: Excel文件处理（保持格式）
- **SQLite/PostgreSQL/MySQL**: 数据库（默认SQLite）

### 前端
- **Vue 3**: 渐进式JavaScript框架
- **Element Plus**: Vue 3组件库
- **Vite**: 快速的前端构建工具
- **Axios**: HTTP客户端

## 项目结构

```
qe-helper-main/
├── backend/                 # 后端代码
│   ├── app/
│   │   ├── api/            # API路由
│   │   │   ├── upload.py   # 上传相关API
│   │   │   └── download.py # 下载相关API
│   │   ├── db/             # 数据库配置
│   │   │   └── database.py
│   │   ├── models.py       # 数据库模型
│   │   ├── schemas.py      # Pydantic模型
│   │   ├── services/       # 业务逻辑服务
│   │   │   ├── excel_service.py    # Excel处理服务
│   │   │   ├── answer_service.py   # 答案生成服务（模拟）
│   │   │   └── task_service.py     # 异步任务服务
│   │   ├── utils/          # 工具类
│   │   │   └── logger.py   # 日志工具
│   │   ├── config.py       # 配置文件
│   │   └── main.py         # FastAPI主应用
│   ├── requirements.txt    # Python依赖
│   ├── run.py              # 启动脚本
│   └── run_celery.py       # Celery Worker启动脚本
├── frontend/               # 前端代码
│   ├── src/
│   │   ├── views/         # 页面组件
│   │   │   └── Home.vue   # 主页面
│   │   ├── services/      # API服务
│   │   │   └── api.js
│   │   ├── router/        # 路由配置
│   │   │   └── index.js
│   │   ├── App.vue        # 根组件
│   │   └── main.js        # 入口文件
│   ├── package.json       # Node依赖
│   └── vite.config.js     # Vite配置
└── README.md              # 项目文档
```

## 安装与运行

### 1. 后端设置

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 复制环境变量文件
cp .env.example .env

# 编辑.env文件，配置数据库和Redis连接
```

### 2. 启动Redis（Celery需要）

```bash
# Windows (需要下载Redis for Windows)
redis-server

# Linux/Mac
sudo systemctl start redis
# 或
redis-server
```

### 3. 启动后端服务

```bash
# 启动FastAPI服务器
python run.py

# 在另一个终端启动Celery Worker
python run_celery.py
# 或使用命令：
# celery -A app.services.task_service.celery_app worker --loglevel=info
```

后端服务默认运行在 `http://localhost:8000`

### 4. 前端设置

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务默认运行在 `http://localhost:5173`

## 使用说明

1. **填写基本信息**
   - 客户名称、客户类型、工号、填表日期
   - 选择答案语言（简体中文/英语）
   - 设置最高分数

2. **上传Excel文件**
   - 点击"选择文件"选择Excel文件
   - 点击"上传并解析"按钮
   - 系统会自动解析Sheet和列信息

3. **配置Excel处理**
   - 为每个Sheet选择是否启用
   - 选择Score列（分数列）
   - 选择答案列（答案填入的位置）
   - 选择问题列（可以多选，支持跨多列）

4. **开始处理**
   - 点击"开始处理"按钮
   - 系统会异步处理Excel
   - 实时查看处理进度

5. **下载结果**
   - 处理完成后，点击"下载处理后的Excel"按钮
   - 下载的文件中，Score和答案单元格会高亮显示

## 数据库设计

### TaskRecord（任务记录表）
- 存储用户填写的基本信息
- 记录任务状态（pending/processing/completed/failed）

### ExcelFile（Excel文件表）
- 存储上传的Excel文件信息
- 保存处理后的文件路径
- 存储Excel配置信息（JSON格式）

### SystemLog（系统日志表）
- 记录所有操作日志
- 支持按任务ID查询日志

## 配置说明

### 后端配置（backend/.env）

```env
# 数据库配置
DATABASE_URL=sqlite:///./qe_helper.db

# Redis配置
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# 文件路径配置
UPLOAD_DIR=./uploads
OUTPUT_DIR=./outputs
LOG_DIR=./logs

# 日志级别
LOG_LEVEL=INFO

# CORS配置
CORS_ORIGINS=["http://localhost:5173","http://localhost:3000"]
```

## 答案生成服务集成

当前的`answer_service.py`是一个模拟实现。要集成真实的答案生成服务，请修改：

```python
# backend/app/services/answer_service.py

def generate_answer(self, question: str, task_id: str) -> Tuple[Optional[str], Optional[float]]:
    # 替换为你的答案生成逻辑
    # 例如：调用API、查询数据库等
    answer = your_answer_generation_function(question)
    score = your_scoring_function(answer, question)
    return answer, score
```

## API接口

### 上传Excel
- **POST** `/api/v1/upload`
- 上传Excel文件并解析

### 处理Excel
- **POST** `/api/v1/process`
- 根据配置处理Excel

### 查询任务状态
- **GET** `/api/v1/status/{task_id}`
- 查询任务处理状态

### 下载Excel
- **GET** `/api/v1/download/{task_id}`
- 下载处理后的Excel文件

## 注意事项

1. **Excel格式保持**
   - 使用`openpyxl`库可以最大程度保持Excel原有格式
   - 只修改指定单元格的值和背景色，不改变其他格式

2. **文件大小限制**
   - 默认最大文件大小为50MB
   - 可在配置文件中修改`MAX_FILE_SIZE`

3. **异步处理**
   - 大文件处理可能需要较长时间
   - 前端会每2秒自动查询任务状态

4. **数据库选择**
   - 默认使用SQLite（适合开发和测试）
   - 生产环境建议使用PostgreSQL或MySQL

## 常见问题

### Q: Excel处理时格式丢失？
A: 确保使用`openpyxl`的`load_workbook`时不要使用`data_only=True`，这会丢失格式。

### Q: Celery任务不执行？
A: 检查Redis是否正常运行，以及Celery Worker是否已启动。

### Q: 前端无法连接后端？
A: 检查CORS配置，确保前端地址在`CORS_ORIGINS`中。

## 开发计划

- [ ] 支持更多Excel格式（.xls等）
- [ ] 添加用户认证和权限管理
- [ ] 支持批量处理多个Excel文件
- [ ] 添加处理历史记录查看
- [ ] 优化大文件处理性能
- [ ] 添加Excel模板验证功能

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！
