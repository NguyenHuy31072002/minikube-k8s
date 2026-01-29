# FastAPI Preview Service

## Mô tả

Dịch vụ FastAPI đơn giản để xem trước hình ảnh. Dịch vụ nhận file hình ảnh qua HTTP POST và trả về hình ảnh đó dưới dạng streaming response.

## Tính năng

- Upload và preview hình ảnh
- Hỗ trợ FastAPI với Uvicorn
- Triển khai trên Kubernetes với Docker

## Cấu trúc dự án

```
.
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker image configuration
├── fastapi-deployment.yaml # Kubernetes deployment
├── fastapi-service.yaml    # Kubernetes service
└── README.md              # Project documentation
```

## Yêu cầu

- Python 3.8+
- Docker
- Minikube
- kubectl

## Cài đặt và chạy

### 1. Clone dự án

```bash
git clone <repository-url>
cd test_k8s
```

### 2. Build Docker image

```bash
docker build -t fastapi-preview .
```

Kiểm tra image đã được tạo:

```bash
docker images | grep fastapi-preview
```

### 3. Triển khai lên Kubernetes

Khởi động Minikube (nếu chưa chạy):

```bash
minikube start
```

Cho Minikube sử dụng Docker image local:

```bash
eval $(minikube docker-env)
```

**Quan trọng:** Sau lệnh này, Docker build sẽ nằm trong Minikube. Build lại image:

```bash
docker build -t fastapi-preview .
```

Deploy lên Kubernetes:

```bash
kubectl apply -f fastapi-deployment.yaml
kubectl apply -f fastapi-service.yaml
```

### 4. Kiểm tra triển khai

Kiểm tra Pod và Service:

```bash
kubectl get pods
kubectl get svc
```

Nếu Pod bị lỗi, xem log:

```bash
kubectl logs <pod-name>
```

Lấy URL để truy cập FastAPI service:

```bash
minikube service fastapi-preview-service --url
```

## API Endpoints

### POST /preview-image

Upload và preview hình ảnh.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (UploadFile)

**Response:**
- Content-Type: image/* (phụ thuộc vào file upload)
- Body: Image stream

**Example:**

```bash
curl -X POST "http://<service-url>/preview-image" \
     -H "accept: image/*" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@<path-to-image>"
```

## Development

### Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### Chạy local

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Truy cập http://localhost:8000/docs để xem API documentation.

## Cleanup

Xóa deployment và service:

```bash
kubectl delete -f fastapi-deployment.yaml
kubectl delete -f fastapi-service.yaml
```

## License

[Thêm license nếu cần]