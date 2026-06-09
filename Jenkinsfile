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

    parameters {
        booleanParam(
            name: 'SEND_TEST_ALERT',
            defaultValue: false,
            description: 'Send a test alert during this build, then continue the smoke pipeline.'
        )
        string(
            name: 'ALERT_EMAIL',
            defaultValue: '',
            description: 'Optional email alert recipients. Separate multiple addresses with commas.'
        )
        password(
            name: 'WECHAT_WEBHOOK_URL',
            defaultValue: '',
            description: 'WeCom robot webhook URL. Example: https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=...'
        )
    }

    environment {
        SMOKE_TEST_DIR = 'api_smoke_test/Hzzb/smoke_tests'
        ALLURE_RESULTS_DIR = 'api_smoke_test/Hzzb/allure-results'
        JUNIT_REPORT = 'api_smoke_test/Hzzb/test-reports/api-smoke-junit.xml'
        REQUIREMENTS_FILE = 'requirements-smoke.txt'
        SMOKE_BASE_URL = 'http://111.0.103.101:5443/'
        SMOKE_TIMEOUT = '10'
        PYTHONUNBUFFERED = '1'
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
    }

    stages {
        stage('Checkout Latest Code') {
            steps {
                checkout scm
                script {
                    env.GIT_COMMIT_SHORT = shOrBatStdout(
                        unixScript: 'git rev-parse --short HEAD',
                        windowsScript: 'git rev-parse --short HEAD'
                    )
                }
            }
        }

        stage('Test Alert') {
            when {
                expression { return params.SEND_TEST_ALERT }
            }
            steps {
                script {
                    notifyAlert(
                        subject: "API Smoke Test Alert: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                        message: """This is a Jenkins API smoke test alert.

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
Commit: ${env.GIT_COMMIT_SHORT ?: 'unknown'}
URL: ${env.BUILD_URL}
"""
                    )
                }
            }
        }

        stage('Prepare Python') {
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
                            "$PYTHON_BIN" -m venv .venv
                            . .venv/bin/activate
                            python -m pip install -r "$REQUIREMENTS_FILE"
                        '''
                    } else {
                        bat '''
                            @echo off
                            where py >nul 2>nul
                            if %ERRORLEVEL% EQU 0 (
                                py -3 -m venv .venv
                            ) else (
                                python -m venv .venv
                            )
                            call .venv\\Scripts\\activate.bat
                            python -m pip install -r "%REQUIREMENTS_FILE%"
                        '''
                    }
                }
            }
        }

        stage('Run API Smoke') {
            steps {
                script {
                    catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                        if (isUnix()) {
                            sh '''
                                set -e
                                rm -rf "$ALLURE_RESULTS_DIR"
                                rm -rf "$(dirname "$JUNIT_REPORT")"
                                mkdir -p "$ALLURE_RESULTS_DIR" "$(dirname "$JUNIT_REPORT")"
                                . .venv/bin/activate
                                python -m pytest "$SMOKE_TEST_DIR" \
                                    --alluredir "$ALLURE_RESULTS_DIR" \
                                    --junitxml "$JUNIT_REPORT" \
                                    -q --tb=short
                            '''
                        } else {
                            bat '''
                                @echo off
                                if exist "%ALLURE_RESULTS_DIR%" rmdir /s /q "%ALLURE_RESULTS_DIR%"
                                for %%I in ("%JUNIT_REPORT%") do if exist "%%~dpI" rmdir /s /q "%%~dpI"
                                mkdir "%ALLURE_RESULTS_DIR%"
                                for %%I in ("%JUNIT_REPORT%") do mkdir "%%~dpI"
                                call .venv\\Scripts\\activate.bat
                                python -m pytest "%SMOKE_TEST_DIR%" --alluredir "%ALLURE_RESULTS_DIR%" --junitxml "%JUNIT_REPORT%" -q --tb=short
                            '''
                        }
                    }
                }
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: "${JUNIT_REPORT}"
                    allure includeProperties: false, jdk: '', results: [[path: "${ALLURE_RESULTS_DIR}"]]
                    archiveArtifacts artifacts: "${ALLURE_RESULTS_DIR}/**,${JUNIT_REPORT}", allowEmptyArchive: true
                }
            }
        }
    }

    post {
        success {
            echo "API smoke success: ${env.JOB_NAME} #${env.BUILD_NUMBER} (${env.GIT_COMMIT_SHORT})"
        }
        failure {
            script {
                def message = """API smoke tests failed.

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
Commit: ${env.GIT_COMMIT_SHORT ?: 'unknown'}
URL: ${env.BUILD_URL}

Please check the Jenkins console log, JUnit results, and Allure report.
"""
                notifyAlert(
                    subject: "API Smoke Failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                    message: message
                )
            }
        }
    }
}

String shOrBatStdout(Map args) {
    if (isUnix()) {
        return sh(script: args.unixScript, returnStdout: true).trim()
    }
    return bat(script: "@echo off\r\n${args.windowsScript}", returnStdout: true).trim()
}

void notifyAlert(Map args) {
    def subject = args.subject
    def message = args.message
    sendWechatAlert(subject, message)
    sendEmailAlert(subject, message)
}

void sendWechatAlert(String subject, String message) {
    def webhook = firstNonBlank(params.WECHAT_WEBHOOK_URL, env.WECHAT_WEBHOOK_URL, env.ALERT_WEBHOOK_URL)
    if (!webhook) {
        echo 'WECHAT_WEBHOOK_URL is not configured; WeCom alert was skipped.'
        return
    }

    def content = "### ${subject}\n${message}"
    def payload = groovy.json.JsonOutput.toJson([
        msgtype: 'markdown',
        markdown: [content: content]
    ])

    catchError(buildResult: 'UNSTABLE', stageResult: 'UNSTABLE') {
        if (isUnix()) {
            def status = sh(
                script: """set +x
response=\$(curl -fsS -X POST -H 'Content-Type: application/json' --data '${shellQuote(payload)}' '${shellQuote(webhook)}')
echo "\$response"
echo "\$response" | grep -q '"errcode"[[:space:]]*:[[:space:]]*0'
""",
                returnStatus: true
            )
            if (status != 0) {
                error('WeCom alert failed. Check WECHAT_WEBHOOK_URL and robot permissions.')
            }
        } else {
            def status = powershell(
                script: """
                    \$ErrorActionPreference = 'Stop'
                    \$payload = @'
${payload}
'@
                    \$webhook = @'
${webhook}
'@
                    \$response = Invoke-RestMethod -Uri \$webhook -Method Post -ContentType 'application/json' -Body \$payload
                    \$response | ConvertTo-Json -Compress
                    if (\$response.errcode -ne 0) {
                        throw "WeCom alert failed: \$($response.errmsg)"
                    }
                """,
                returnStatus: true
            )
            if (status != 0) {
                error('WeCom alert failed. Check WECHAT_WEBHOOK_URL and robot permissions.')
            }
        }
    }
}

void sendEmailAlert(String subject, String message) {
    def recipients = env.ALERT_EMAIL?.trim()
    if (recipients) {
        catchError(buildResult: 'UNSTABLE', stageResult: 'UNSTABLE') {
            mail(
                to: recipients,
                subject: subject,
                body: message
            )
        }
    } else {
        echo 'ALERT_EMAIL is not configured; email alert was skipped.'
    }
}

String firstNonBlank(Object... values) {
    for (value in values) {
        def text = value?.toString()?.trim()
        if (text) {
            return text
        }
    }
    return ''
}

String shellQuote(String value) {
    return value.replace("'", "'\"'\"'")
}
