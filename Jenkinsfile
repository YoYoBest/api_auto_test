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
            name: 'DINGTALK_WEBHOOK_URL',
            defaultValue: '',
            description: 'DingTalk robot webhook URL. Example: https://oapi.dingtalk.com/robot/send?access_token=...'
        )
        password(
            name: 'DINGTALK_SECRET',
            defaultValue: '',
            description: 'Optional DingTalk robot secret for signed webhooks.'
        )
        string(
            name: 'DINGTALK_KEYWORD',
            defaultValue: '\u63a5\u53e3\u81ea\u52a8\u5316\u544a\u8b66',
            description: 'Keyword text required by DingTalk robot security settings.'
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
                        subject: "\u63a5\u53e3\u81ea\u52a8\u5316\u544a\u8b66 API Smoke Test Alert: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                        message: """\u6267\u884c\u6210\u529f\uff0c\u63a5\u53e3\u65e0\u62a5\u9519\u3002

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
            script {
                def message = """\u6267\u884c\u6210\u529f\uff0c\u63a5\u53e3\u65e0\u62a5\u9519\u3002

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
Commit: ${env.GIT_COMMIT_SHORT ?: 'unknown'}
URL: ${env.BUILD_URL}
"""
                notifyAlert(
                    subject: "\u63a5\u53e3\u81ea\u52a8\u5316\u544a\u8b66 API Smoke Success: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                    message: message
                )
            }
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
    sendDingTalkAlert(subject, message)
    sendEmailAlert(subject, message)
}

void sendDingTalkAlert(String subject, String message) {
    def webhook = firstNonBlank(env.DINGTALK_WEBHOOK_URL, env.ALERT_WEBHOOK_URL)
    if (!webhook) {
        echo 'DINGTALK_WEBHOOK_URL is not configured; DingTalk alert was skipped.'
        return
    }

    def secret = firstNonBlank(env.DINGTALK_SECRET)
    def targetWebhook = buildDingTalkWebhook(webhook, secret)
    def keyword = firstNonBlank(env.DINGTALK_KEYWORD, '\u63a5\u53e3\u81ea\u52a8\u5316\u544a\u8b66')
    def title = "${keyword} ${subject}"
    def content = "### ${title}\n${message}"
    def payload = groovy.json.JsonOutput.toJson([
        msgtype: 'markdown',
        markdown: [
            title: title,
            text: content
        ]
    ])

    catchError(buildResult: 'UNSTABLE', stageResult: 'UNSTABLE') {
        if (isUnix()) {
            def status = withEnv(['DINGTALK_WEBHOOK=' + targetWebhook, 'DINGTALK_PAYLOAD=' + payload]) {
                sh(
                    script: '''set +x
response=$(curl -fsS -X POST -H 'Content-Type: application/json' --data "$DINGTALK_PAYLOAD" "$DINGTALK_WEBHOOK")
echo "$response"
echo "$response" | grep -q '"errcode"[[:space:]]*:[[:space:]]*0'
''',
                    returnStatus: true
                )
            }
            if (status != 0) {
                error('DingTalk alert failed. Check DINGTALK_WEBHOOK_URL, DINGTALK_SECRET, and robot security settings.')
            }
        } else {
            def status = withEnv(['DINGTALK_WEBHOOK=' + targetWebhook, 'DINGTALK_PAYLOAD=' + payload]) {
                powershell(
                    script: '''
                    $ErrorActionPreference = 'Stop'
                    $response = Invoke-RestMethod -Uri $env:DINGTALK_WEBHOOK -Method Post -ContentType 'application/json' -Body $env:DINGTALK_PAYLOAD
                    $response | ConvertTo-Json -Compress
                    if ($response.errcode -ne 0) {
                        throw "DingTalk alert failed: $($response.errmsg)"
                    }
''',
                    returnStatus: true
                )
            }
            if (status != 0) {
                error('DingTalk alert failed. Check DINGTALK_WEBHOOK_URL, DINGTALK_SECRET, and robot security settings.')
            }
        }
    }
}

String buildDingTalkWebhook(String webhook, String secret) {
    if (!secret) {
        return webhook
    }

    return withEnv(['DINGTALK_WEBHOOK_TO_SIGN=' + webhook, 'DINGTALK_SECRET_TO_SIGN=' + secret]) {
        if (isUnix()) {
            return sh(
                script: '''set +x
PYTHON_BIN=python3
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    PYTHON_BIN=python
fi
"$PYTHON_BIN" - <<'PY'
import base64
import hashlib
import hmac
import os
import time
import urllib.parse

webhook = os.environ['DINGTALK_WEBHOOK_TO_SIGN']
secret = os.environ['DINGTALK_SECRET_TO_SIGN']
timestamp = str(round(time.time() * 1000))
string_to_sign = f'{timestamp}\\n{secret}'
digest = hmac.new(
    secret.encode('utf-8'),
    string_to_sign.encode('utf-8'),
    digestmod=hashlib.sha256,
).digest()
sign = urllib.parse.quote_plus(base64.b64encode(digest).decode('utf-8'))
separator = '&' if '?' in webhook else '?'
print(f'{webhook}{separator}timestamp={timestamp}&sign={sign}')
PY
''',
                returnStdout: true
            ).trim()
        }

        return powershell(
            script: '''
                $ErrorActionPreference = 'Stop'
                $webhook = $env:DINGTALK_WEBHOOK_TO_SIGN
                $secret = $env:DINGTALK_SECRET_TO_SIGN
                $timestamp = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
                $stringToSign = "$timestamp`n$secret"
                $hmac = [System.Security.Cryptography.HMACSHA256]::new([Text.Encoding]::UTF8.GetBytes($secret))
                $sign = [Convert]::ToBase64String($hmac.ComputeHash([Text.Encoding]::UTF8.GetBytes($stringToSign)))
                $encodedSign = [System.Uri]::EscapeDataString($sign)
                $separator = if ($webhook.Contains('?')) { '&' } else { '?' }
                Write-Output "${webhook}${separator}timestamp=${timestamp}&sign=${encodedSign}"
''',
            returnStdout: true
        ).trim()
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
