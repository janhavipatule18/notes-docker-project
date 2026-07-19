# 📝  Notes App – Docker, Jenkins & Kubernetes

## 📌 Project Overview

This project is a **Django Notes Management Application** with a **MySQL** database. It started as a Dockerized application, was later integrated into a **Jenkins CI/CD pipeline**, and has now been deployed on **Kubernetes** using a **Kind (Kubernetes in Docker)** cluster.

The project demonstrates how a web application can evolve from local containerization to orchestration using Kubernetes while providing hands-on experience with deployment, networking, and troubleshooting.

---

# 🚀 Tech Stack

* Python
* Django
* MySQL
* Docker
* Docker Compose
* Jenkins
* Kubernetes (Kind)
* kubectl
* Git & GitHub

---

# 🏗️ Architecture

<img width="1536" height="1024" alt="ChatGPT Image Jul 19, 2026, 10_45_52 PM" src="https://github.com/user-attachments/assets/d4e7607c-9a61-44d1-bea8-b9e5a3fefc77" />




Application Flow:

```
Browser
    │
kubectl port-forward
    │
Kubernetes Service
    │
Django Pod
    │
MySQL Service
    │
MySQL Pod
```

---

# 📂 Project Structure

```
notes-docker-project/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── namespace.yml
├── deployment.yml
├── service.yml
├── mysql-deployment.yml
├── mysql-service.yml
├── config/
├── notes/
├── templates/
└── manage.py
```

---

# ✨ Features

* Create, view and manage notes
* Django backend with MySQL database
* Dockerized application
* Multi-container setup using Docker Compose
* Jenkins CI/CD integration
* Kubernetes Deployment
* Kubernetes Services
* Namespace-based resource isolation
* Application accessible using `kubectl port-forward`

---

# 🚀 Deployment

## Docker

```bash
docker compose up --build
```

---

## Kubernetes

Create the namespace

```bash
kubectl apply -f namespace.yml
```

Deploy MySQL

```bash
kubectl apply -f mysql-deployment.yml
kubectl apply -f mysql-service.yml
```

Deploy the Django application

```bash
kubectl apply -f deployment.yml
kubectl apply -f service.yml
```

Access the application

```bash
kubectl port-forward service/notes-docker-project 8000:8000 -n notes-docker-project
```

Open:

```
http://localhost:8000
```

---

# 📚 Key Learnings

During this project, I gained hands-on experience with:

* Docker containerization
* Docker Compose
* Jenkins CI/CD basics
* Kubernetes Deployments
* Kubernetes Services
* Kubernetes Namespaces
* Port Forwarding
* Container image management in Kind
* Django-MySQL integration
* Running Django migrations
* Using `kubectl logs`, `kubectl describe`, and `kubectl exec`
* Troubleshooting real-world Kubernetes issues including:

  * ImagePullBackOff
  * CrashLoopBackOff
  * MySQL initialization failures
  * Disk space issues
  * Database migration errors
  * Service connectivity and DNS resolution

---

# 🎯 Future Improvements

* Persistent Volumes
* ConfigMaps
* Secrets
* Ingress
* Helm Charts
* Deploying on AWS Kubernetes (EKS)
* Monitoring with Prometheus & Grafana

---

## 👩‍💻 Author

**Janhavi Patule**

B.Sc. Computer Science Student | DevOps Enthusiast

Currently learning and building hands-on projects in Docker, Jenkins, Kubernetes, Linux, and Cloud technologies.


Learning DevOps through practical hands-on projects 🚀
