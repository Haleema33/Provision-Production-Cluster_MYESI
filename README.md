# MyESI – Production Kubernetes Cluster (prod.myesi.cloud)

A fully deployed production-grade Kubernetes environment for the MyESI microservices platform.

This repository contains manifests and monitoring configuration for a production namespace with:

- Production namespace
- Secrets management (Stripe, JWT, DB)
- Path-based microservice routing
- Autoscaling (HPA)
- Monitoring (Prometheus + Grafana)
- Ingress exposure via `prod.myesi.cloud`

🚀 **1. Production Environment Overview**

Your production cluster is deployed at:

http://prod.myesi.cloud/

Microservices exposed via path-based routing:

| Service | URL |
|---|---|
| API Gateway | http://prod.myesi.cloud/ |
| Billing Service | http://prod.myesi.cloud/billing |
| Auth Service | http://prod.myesi.cloud/auth |
| Risk Service | http://prod.myesi.cloud/risk |
| Scanner Service | http://prod.myesi.cloud/scanner |
| SBOM Service | http://prod.myesi.cloud/sbom |
| Grafana Dashboard | http://prod.myesi.cloud/grafana |

📁 **2. Folder Structure**

```
myesi-infra/
│
├── api-gateway
├── auth
├── billing
├── risk
├── sbom
├── scanner
├── manifests/                 # All deployments, services, ingress for production
│     ├── api-gateway/
│     ├── billing/
│     ├── auth/
│     ├── risk/
│     ├── sbom/
│     ├── scanner/
│     └── ingress-prod.yaml
│
├── monitoring/                # Monitoring & logging stack
│     ├── prometheus.yaml
│     └── grafana.yaml
│
└── README.md                  # This file
```

🔐 **3. Production Secrets Setup**

All sensitive keys are stored as Kubernetes secrets in the `production` namespace.

Stripe

```powershell
kubectl create secret generic stripe-secrets --from-literal="STRIPE_PUBLISHABLE_KEY=sk_PUBLISHABLE_xxx" -n production
```

JWT

```powershell
kubectl create secret generic jwt-secrets --from-literal="JWT_SECRET=your_jwt_secret" -n production
```

Database

```powershell
kubectl create secret generic db-credentials `
	--from-literal="DB_USER=postgres" `
	--from-literal="DB_PASS=your_db_password" `
	--from-literal="DB_HOST=postgres-prod" `
	-n production
```

🏗 **4. Deploying Microservices to Production**

From repo root:

```powershell
kubectl apply -f .\manifests\ -n production
```

This deploys:

- API Gateway
- Auth Service
- Billing Service
- Risk Service
- Scanner Service
- SBOM Service
- Ingress Controller rules

📈 **5. Enabling Autoscaling (HPA)**

Example for API Gateway:

```powershell
kubectl autoscale deployment api-gateway `
	--cpu-percent=70 `
	--min=2 `
	--max=10 `
	-n production
```

Check:

```powershell
kubectl get hpa -n production
```

📊 **6. Monitoring Stack (Prometheus + Grafana)**

Deploy:

```powershell
kubectl apply -f .\monitoring\prometheus.yaml -n production
kubectl apply -f .\monitoring\grafana.yaml -n production
```

Grafana Access:

http://prod.myesi.cloud/grafana

Default Login (placeholder — replace with real values)

- username: `admin`
- password: `secret`

(Do NOT publish real secrets in public repos.)

Add Prometheus as a data source:

```
http://prometheus.production.svc.cluster.local:9090
```

🌐 **7. Ingress Routing (prod.myesi.cloud)**

Example structure from `ingress-prod.yaml`:

- path: `/`
	backend:
		service:
			name: `api-gateway`
			port:
				number: 80

- path: `/billing`
	backend:
		service:
			name: `billing`
			port:
				number: 80

This enables URLs like:

http://prod.myesi.cloud/billing
http://prod.myesi.cloud/auth

🩺 **8. Production Health Checks**

Pods

```powershell
kubectl get pods -n production
```

All should be `Running`.

Services

```powershell
kubectl get svc -n production
```

All should have `ClusterIP`.

Ingress

```powershell
kubectl get ingress -n production
```

Should show:

HOSTS: `prod.myesi.cloud`
ADDRESS: `<your-ingress-ip>`

🧪 **9. How Another Developer Can Test the Cluster**

1. Clone the repo

```powershell
git clone https://github.com/haleema33/Provision-Production-Cluster_MYESI
cd myesi-infra
```

2. Enable Kubernetes (Docker Desktop or Minikube)
3. Apply manifests

```powershell
kubectl apply -f .\manifests\ -n production
kubectl apply -f .\monitoring\ -n production
```

4. Add secrets (dummy values)

```powershell
kubectl create secret generic stripe-secrets --from-literal="STRIPE_LIVE_KEY=test" -n production
kubectl create secret generic jwt-secrets --from-literal="JWT_SECRET=test" -n production
kubectl create secret generic db-credentials --from-literal="DB_USER=postgres" --from-literal="DB_PASS=test" --from-literal="DB_HOST=postgres" -n production
```

5. Test services

```powershell
kubectl port-forward svc/api-gateway 8080:80 -n production
```

Then open:

http://localhost:8080/api/gateway/docs

🎯 **10. Final Deliverable Summary**

This repository provides:

✔ Fully deployed production microservices
✔ Autoscaling via HPA
✔ Real production secrets (stored as Kubernetes secrets)
✔ Path-based ingress routing
✔ Full observability stack (Prometheus + Grafana)
✔ Public endpoints at: http://prod.myesi.cloud/
✔ Instructions for other developers to run/test the environment

---
