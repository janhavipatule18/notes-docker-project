pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git branch: 'main', url: 'https://github.com/janhavipatule18/notes-docker-project.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t notes-app .'
            }
        }

        stage('Stop Old Container') {
            steps {
                sh 'docker stop notes-app || true'
                sh 'docker rm notes-app || true'
            }
        }

        stage('Deploy App') {
            steps {
                sh 'docker run -d -p 8000:8000 --name notes-app notes-app'
            }
        }

        stage('Verify') {
            steps {
                sh 'docker ps | grep notes-app || true'
            }
        }

    }
}
