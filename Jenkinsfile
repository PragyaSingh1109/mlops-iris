pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/PragyaSingh1109/mlops-iris.git'
            }
        }
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t pragyasingh11/mlops-iris:latest .'
            }
        }
        stage('Push to DockerHub') {
            steps {
                sh 'docker push pragyasingh11/mlops-iris:latest'
            }
        }
    }
}
