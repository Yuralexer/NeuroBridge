pipeline {
    agent any

    options {
        timestamps()
    }

    stages {
        stage('Build') {
            steps {
                echo 'Installing project dependencies...'
                sh 'uv sync --dev'
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated tests...'
                sh 'uv run pytest --junitxml=test-results.xml'
            }
            post {
                always {
                    junit allowEmptyResults: true,
                          testResults: 'test-results.xml'
                }
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying NeuroBridge...'
                echo 'Deployment simulation completed successfully!'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }
        failure {
            echo 'CI/CD Pipeline failed!'
        }
    }
}
