#  Cloud File Storage System

### A Cloud-Based File Management Application Using Python, Flask, Docker and AWS S3

A cloud-based file storage application that allows users to upload, view, download and delete files using Amazon S3.

The application is developed using Python and Flask, integrated with AWS S3 through Boto3, and containerised using Docker for portability and easier deployment.

---

##  Project Overview

The Cloud File Storage System demonstrates how a web application can integrate with cloud storage services to provide file management functionality.

Users can interact with a web interface to manage their files, while Amazon S3 handles the actual cloud storage.

The project focuses on practical implementation of cloud computing concepts, AWS services, application development and containerisation.

##  Features

-  **File Upload:** Upload files directly to Amazon S3 through the web interface.
-  **File Download:** Retrieve and download files stored in the S3 bucket.
-  **File Deletion:** Delete stored files from Amazon S3.
-  **File Listing:** View files currently stored in the cloud.
-  **Live Dashboard:** Automatically refresh the file list after uploading or deleting files.
-  **Private Cloud Storage:** Store files in a private S3 bucket.
-  **Docker Support:** Run the Flask application inside a Docker container.

##  Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Dynamic frontend interactions |
| Amazon S3 | Cloud file storage |
| AWS IAM | Access control and permissions |
| Boto3 | Python SDK for AWS integration |
| Docker | Application containerisation |
| Ubuntu (WSL2) | Development environment |
| Git | Version control |

---

##  System Architecture

The application uses a simple architecture connecting the frontend, Flask backend and AWS cloud storage.

```text
             User / Web Browser
                     |
                     v
              HTML / CSS / JS
                     |
                     v
              Flask Backend
              (Python)
                     |
                     v
                 Boto3 SDK
                     |
                     v
                Amazon S3
             (Private Bucket)
```

### How It Works

1. The user interacts with the web interface.
2. Flask receives file management requests.
3. Boto3 communicates with Amazon S3.
4. AWS IAM permissions control access to the S3 bucket.
5. Amazon S3 stores and retrieves the files.

### Docker Architecture

The Flask application and its Python dependencies are packaged into a Docker image.

A Docker container runs the application and communicates with Amazon S3 using AWS credentials provided through a read-only local configuration mount during development.

---

##  Project Screenshots

### 1. Portfolio Homepage
![Portfolio Homepage](docs/screenshots/homepage.png)

### 2. Cloud File Upload
![File Upload Interface](docs/screenshots/file-upload.png)

### 3. AWS S3 File Dashboard
![Cloud Storage Dashboard](docs/screenshots/cloud-dashboard.png)

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.12+
- Git
- Docker Desktop
- An AWS account
- An Amazon S3 bucket

### 1. Clone the Repository

```bash
git clone https://github.com/paramdotcom/cloud-file-storage.git
cd cloud-file-storage
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS Credentials

Configure your AWS credentials using the AWS CLI:

```bash
aws configure
```

Provide your IAM user's access credentials and set the region to:

```text
ap-south-1
```

**Security:** Never upload AWS access keys or secret keys to GitHub.

### 5. Run the Application

```bash
python run.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

### 6. Run Using Docker

Build the Docker image:

```bash
docker build -t cloud-file-storage .
```

Run the container:

```bash
docker run --rm -p 5000:5000 \
-v "$HOME/.aws:/root/.aws:ro" \
--name cloud-file-storage-app \
cloud-file-storage
```

Open:

```text
http://localhost:5000
```

---

##  Security

- Amazon S3 bucket configured with Block Public Access enabled.
- AWS IAM policy provides controlled access to project storage.
- AWS credentials are kept outside the project source code.
- Docker accesses local AWS credentials through a read-only mount during development.
- No AWS access keys or secret keys should be committed to GitHub.

##  Future Improvements

- Deploy the application on AWS EC2.
- Configure an IAM role for secure EC2-to-S3 access.
- Implement user authentication.
- Add file type and file size validation.
- Improve application error handling.
- Add automated testing.

##  Author

**Param Bhosale**

MCA | Cloud Computing

- GitHub: [paramdotcom](https://github.com/paramdotcom)
- Location: Panvel, Maharashtra, India

---

 If you find this project interesting, feel free to explore the repository!