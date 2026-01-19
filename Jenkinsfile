pipeline {
    agent any

    stages {
        stage('Check Python') {
            steps {
                bat '"C:\\Users\\Finex\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" --version'
            }
        }

        stage('Install dependencies') {
            steps {
                bat '"C:\\Users\\Finex\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Django Check') {
            steps {
                bat '"C:\\Users\\Finex\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" manage.py check'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"C:\\Users\\Finex\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" manage.py test'
            }
        }
    }
}