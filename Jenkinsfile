pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/PragyaSingh1109/mlops-iris.git'
            }
        }
        stage('Build') {
            steps {
                bat 'docker build -t pragyasingh11/mlops-iris:latest .'
            }
        }
        stage('Push') {
            steps {
                bat 'echo dckr_pat_tumhara_token | docker login -u pragyasingh11 --password-stdin'
                bat 'docker push pragyasingh11/mlops-iris:latest'
            }
        }
    }
}
