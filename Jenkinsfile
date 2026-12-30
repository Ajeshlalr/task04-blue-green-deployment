pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Ajeshlalr/task04-blue-green-deployment.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t task04-blue-green-app:latest .'
            }
        }

        stage('Deploy Green') {
            steps {
                sh '''
                    docker rm -f task04-green || true

                    docker run -d \
                      --name task04-green \
                      -p 127.0.0.1:8082:5000 \
                      -e APP_VERSION=2.0 \
                      -e APP_COLOR=GREEN \
                      task04-blue-green-app:latest
                '''
            }
        }

        stage('Green Smoke Test') {
            steps {
                sh '''
                    sleep 3
                    curl -fsS http://localhost:8082/health
                    curl -fsS http://localhost:8082/health | grep -q '"status":"healthy"'
                '''
            }
        }

        stage('Switch Traffic to Green') {
            steps {
                sh 'sudo -n /usr/local/bin/task04-deploy.sh green'
            }
        }
    }

    post {
        failure {
            echo 'Deployment failed! Rolling back to BLUE.'
            sh 'sudo -n /usr/local/bin/task04-deploy.sh blue'
        }

        success {
            echo 'SUCCESS: GREEN deployment completed!'
        }

        always {
            echo 'Blue-Green pipeline execution completed.'
        }
    }
}
