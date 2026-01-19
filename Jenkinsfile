pipeline {
    agent any

    stages {
        stage('Check Python') {
            steps {
                bat 'py -3 --version'
            }
        }

        stage('Install dependencies') {
            steps {
                bat 'py -3 -m pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                bat 'py -3 manage.py test'
            }
        }
    }
}
