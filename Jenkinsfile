pipeline{
    agent{
        label "slave"
    }
    environment {
        DOCKERHUB_CREDENTIALS = credentials('slave')
    }
    stages {
        stage("Cleanup the old containers & images") {
            steps {
                sh "docker rm -f auth-container product-container order-container || true"

                sh "docker rmi -f auth-service:v1 product-services:v1 order-services:v1 || true"

                sh "docker rmi -f learningdocker2206/auth-service:v1 || true"
                sh "docker rmi -f learningdocker2206/order-services:v1 || true"
                sh "docker rmi -f learningdocker2206/product-services:v1 || true"
            }
        }
        stage ("Build a auth-serviceimage") {
            steps {
                sh "docker build -t auth-service:v1 ./auth-service"
                sh "docker build -t product-services:v1 ./product-services"
                sh "docker build -t order-services:v1 ./order-services"
            }
        }
        stage("docker login to dockerhub") {
            steps {

                sh "echo $DOCKERHUB_CREDENTIALS_PSW | docker login -u $DOCKERHUB_CREDENTIALS_USR --password-stdin"
            }
        }
        stage("Tag the images") {
            steps {
                sh "docker tag auth-service:v1 learningdocker2206/auth-service:v1"
                sh "docker tag product-services:v1 learningdocker2206/product-services:v1"
                sh "docker tag order-services:v1 learningdocker2206/order-services:v1"
            }
        }
        stage ("Push the images to dockerhub") {
            steps {
                sh "docker push learningdocker2206/auth-service:v1"
                sh "docker push learningdocker2206/product-services:v1"
                sh "docker push learningdocker2206/order-services:v1 "
            }  
        }
        stage ("verify the images in dockerhub") {
            steps {
                sh "docker images"
            }
        }
        stage ("deploy the k8s pods") {
            steps {
                sh "kubectl apply -f k8s/"
                sh "kubectl get pods,deployments"
                sh "kubectl get pods"
            }
        }

    }
}
