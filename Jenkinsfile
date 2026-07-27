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
                withCredentials([usernamePassword(credentialsId: 'docker-hub-credentials', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    bat '''
                        @echo off
                        echo %DOCKER_PASS%| docker login -u %DOCKER_USER% --password-stdin
                        docker push pragyasingh11/mlops-iris:latest
                    '''
                }
            }
        }
    }
}
