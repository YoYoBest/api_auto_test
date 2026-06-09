pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
        buildDiscarder(logRotator(numToKeepStr: '30', artifactNumToKeepStr: '10'))
    }

    triggers {
        cron('TZ=Asia/Shanghai\n0 10 * * *')
    }

    environment {
        SMOKE_TEST_DIR = 'api_smoke_test/Hzzb/smoke_tests'
        ALLURE_RESULTS_DIR = 'api_smoke_test/Hzzb/allure-results'
        SMOKE_BASE_URL = 'http://111.0.103.101:5443/'
        SMOKE_TIMEOUT = '10'
        PYTHONUNBUFFERED = '1'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                script {
                    if (isUnix()) {
                        sh '''
                            set -e
                            if command -v python3 >/dev/null 2>&1; then
                                PYTHON_BIN=python3
                            else
                                PYTHON_BIN=python
                            fi
                            "$PYTHON_BIN" -m pip install --user pytest requests allure-pytest pycryptodome python-dotenv
                        '''
                    } else {
                        bat '''
                            where py >nul 2>nul
                            if %ERRORLEVEL% EQU 0 (
                                py -3 -m pip install pytest requests allure-pytest pycryptodome python-dotenv
                            ) else (
                                python -m pip install pytest requests allure-pytest pycryptodome python-dotenv
                            )
                        '''
                    }
                }
            }
        }

        stage('API Smoke') {
            steps {
                script {
                    if (isUnix()) {
                        sh '''
                            set -e
                            rm -rf "$ALLURE_RESULTS_DIR"
                            mkdir -p "$ALLURE_RESULTS_DIR"
                            if command -v python3 >/dev/null 2>&1; then
                                PYTHON_BIN=python3
                            else
                                PYTHON_BIN=python
                            fi
                            "$PYTHON_BIN" -m pytest "$SMOKE_TEST_DIR" --alluredir "$ALLURE_RESULTS_DIR" -q --tb=short
                        '''
                    } else {
                        bat '''
                            if exist "%ALLURE_RESULTS_DIR%" rmdir /s /q "%ALLURE_RESULTS_DIR%"
                            mkdir "%ALLURE_RESULTS_DIR%"
                            where py >nul 2>nul
                            if %ERRORLEVEL% EQU 0 (
                                py -3 -m pytest "%SMOKE_TEST_DIR%" --alluredir "%ALLURE_RESULTS_DIR%" -q --tb=short
                            ) else (
                                python -m pytest "%SMOKE_TEST_DIR%" --alluredir "%ALLURE_RESULTS_DIR%" -q --tb=short
                            )
                        '''
                    }
                }
            }
            post {
                always {
                    allure includeProperties: false, jdk: '', results: [[path: "${ALLURE_RESULTS_DIR}"]]
                    archiveArtifacts artifacts: "${ALLURE_RESULTS_DIR}/**", allowEmptyArchive: true
                }
            }
        }
    }

    post {
        failure {
            script {
                def recipients = env.ALERT_EMAIL?.trim()
                if (recipients) {
                    mail(
                        to: recipients,
                        subject: "API Smoke Failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                        body: """API smoke tests failed.

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
URL: ${env.BUILD_URL}

Please check the Jenkins console log and Allure report.
"""
                    )
                } else {
                    echo 'ALERT_EMAIL is not configured; failure email notification was skipped.'
                }
            }
        }
    }
}
