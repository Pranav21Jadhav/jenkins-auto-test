// Jenkinsfile
pipeline {
    // 1. Define the agent
    // We'll use a standard python docker image for our build environment
    agent { 
        docker { 
            image 'python:3.9-slim' 
        }
    }

    stages {
        // Stage 1: Install dependencies
        stage('Install Dependencies') {
            steps {
                // 'sh' runs a shell command inside the docker container
                sh 'pip install -r requirements.txt'
            }
        }

        // Stage 2: Run tests
        stage('Test') {
            steps {
                // This is the key command
                // 'pytest' will automatically find 'test_app.py'
                // If tests pass, the stage succeeds.
                // If any test fails, pytest exits with an error, failing the stage.
                sh 'pytest'
            }
        }
    }

    post {
        // This 'always' block runs regardless of pass or fail
        always {
            echo 'Pipeline finished.'
            // Clean up the workspace
            cleanWs()
        }
    }
}