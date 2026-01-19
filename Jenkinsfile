pipeline {
    agent any

    environment {
        PYTHON = 'pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\Finex\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
    }

    stages {
        stage('Check Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Install dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Django Check') {
            steps {
                bat '"%PYTHON%" manage.py check'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" manage.py test'
            }
        }
    }
}
'
    }

    stages {
        stage('Check Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Install dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Django Check') {
            steps {
                bat '"%PYTHON%" manage.py check'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" manage.py test'
            }
        }
    }
}
