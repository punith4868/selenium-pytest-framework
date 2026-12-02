
pipeline {
    agent any

    stages {
        stage('Verify Environment') {
            steps {
                bat '"%PYTHON_HOME%\\python.exe" --version'
                bat '"C:\\Program Files\\Git\\cmd\\git.exe" --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON_HOME%\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Execute Automation Tests') {
            steps {
                bat 'if not exist reports mkdir reports'
                bat '"%PYTHON_HOME%\\python.exe" -m pytest -v -s test_sele.py --html=reports\\report.html --self-contained-html --junitxml=reports/junit-results.xml'
            }
        }
	stage('Quality Gate') {
    steps {
        script {
            def result = readFile('reports/junit-results.xml')

            if (result.contains('failures="0"') &&
                result.contains('errors="0"')) {
                echo 'QUALITY GATE PASSED'
            } else {
                error 'QUALITY GATE FAILED: Test failures detected'
            }
        }
    }
}
    }

    post {
        always {
	    junit testResults: 'reports/junit-results.xml',
      			  allowEmptyResults: true

            archiveArtifacts artifacts: 'reports/**',
                             allowEmptyArchive: true
	    publishHTML(target: [
            reportDir: 'reports',
            reportFiles: 'report.html',
            reportName: 'Selenium Pytest Report',
            keepAll: true,
            alwaysLinkToLastBuild: true,
            allowMissing: true
        ])
        archiveArtifacts artifacts: 'screenshots/**/*.png',
                 allowEmptyArchive: true
        }
        success {
            echo 'Automation execution completed successfully!'
        }
        failure {
            echo 'Automation execution failed. Check console logs.'
        }
    }
}
