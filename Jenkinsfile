pipeline {
    agent any
    environment {
        PYTHONUNBUFFERED = '1'
        DOCKER_IMAGE_NAME = 'library-management-platform'
        IMAGE_TAG = "v1.${BUILD_NUMBER}"
    }
    stages {
        stage('SCM Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Environment Setup & Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }
        stage('Code Linting') {
            steps {
                sh '''
                    . venv/bin/activate
                    flake8 app/ database/ --count --select=E9,F63,F7,F82 --show-source --statistics
                '''
            }
        }
        stage('Automated Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    mkdir -p reports
                    pytest -v --cov=app --junitxml=reports/test-results.xml tests/
                '''
            }
        }
        stage('Build Docker Artifact') {
            steps {
                sh '''
                    docker build -t ${DOCKER_IMAGE_NAME}:${IMAGE_TAG} .
                    docker tag ${DOCKER_IMAGE_NAME}:${IMAGE_TAG} ${DOCKER_IMAGE_NAME}:latest
                '''
            }
        }
    }
    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/test-results.xml'
        }
        success {
            echo "CI/CD Pipeline succeeded for build #${BUILD_NUMBER}!"
        }
    }
}
