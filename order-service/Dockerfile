FROM python:3.11

WORKDIR /app

# 1. 先复制依赖文件（利用缓存）
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 2. 再复制全部代码
COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]