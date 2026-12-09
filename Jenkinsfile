pipeline {
    agent any

    environment {
        CARGO_DIR = 'C:\\cargo'
    }

    stages {
        stage('Build') {
            steps {
                echo 'Building the project...'
                bat 'python -m venv venv'
                bat 'venv\\Scripts\\python -m pip install -r requirements.txt'
                bat 'venv\\Scripts\\python -m py_compile app.py'
                bat 'if not exist dist mkdir dist'
                bat 'venv\\Scripts\\python -m zipfile -c dist\\app.zip app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
                bat 'venv\\Scripts\\python -m pytest -v --junitxml=report.xml'
            }
            post {
                always {
                    junit 'report.xml'
                }
            }
        }

        stage('Deliver') {
            steps {
                echo 'Delivering build to the cargo folder...'
                bat 'if not exist "%CARGO_DIR%" mkdir "%CARGO_DIR%"'
                bat 'copy /Y dist\\app.zip "%CARGO_DIR%\\"'
                archiveArtifacts artifacts: 'dist/*.zip', fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'Pipeline finished successfully!'
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}