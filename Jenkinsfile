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
        string(
            name: 'JENKINS_PUBLIC_URL',
            defaultValue: '',
            description: 'Optional public Jenkins root URL fallback. Leave blank to auto-detect a non-localhost URL.'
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
                    def buildUrl = publicBuildUrl()
                    notifyAlert(
                        subject: "API Smoke Test Alert: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                        message: """\u6267\u884c\u6210\u529f\uff0c\u63a5\u53e3\u65e0\u62a5\u9519\u3002

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
Commit: ${env.GIT_COMMIT_SHORT ?: 'unknown'}
URL: ${buildUrl}
Allure: ${publicAllureUrl(buildUrl)}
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
                def buildUrl = publicBuildUrl()
                def message = """\u6267\u884c\u6210\u529f\uff0c\u63a5\u53e3\u65e0\u62a5\u9519\u3002

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
Commit: ${env.GIT_COMMIT_SHORT ?: 'unknown'}
URL: ${buildUrl}
Allure: ${publicAllureUrl(buildUrl)}
"""
                notifyAlert(
                    subject: "API Smoke Success: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                    message: message
                )
            }
        }
        failure {
            script {
                def buildUrl = publicBuildUrl()
                def message = """API smoke tests failed.

Job: ${env.JOB_NAME}
Build: #${env.BUILD_NUMBER}
Commit: ${env.GIT_COMMIT_SHORT ?: 'unknown'}
URL: ${buildUrl}
Allure: ${publicAllureUrl(buildUrl)}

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

String publicBuildUrl() {
    return toPublicJenkinsUrl(env.BUILD_URL)
}

String publicAllureUrl(String buildUrl) {
    if (!buildUrl) {
        return ''
    }
    return buildUrl.endsWith('/') ? "${buildUrl}allure/" : "${buildUrl}/allure/"
}

String toPublicJenkinsUrl(String url) {
    def originalUrl = url?.trim()
    if (!originalUrl) {
        return ''
    }

    def originalBaseUrl = rootUrlOf(originalUrl)
    def publicBaseUrl = resolvePublicJenkinsBaseUrl(originalUrl)
    if (!publicBaseUrl) {
        return originalUrl
    }

    if (originalBaseUrl && originalUrl.startsWith(originalBaseUrl)) {
        return normalizeRootUrl(publicBaseUrl) + originalUrl.substring(originalBaseUrl.length())
    }

    return originalUrl
}

String resolvePublicJenkinsBaseUrl(String buildUrl) {
    def configuredUrl = normalizeRootUrl(firstNonBlank(env.JENKINS_PUBLIC_URL, env.PUBLIC_JENKINS_URL))
    if (configuredUrl) {
        echo "Using configured public Jenkins URL: ${configuredUrl}"
        return configuredUrl
    }

    def buildBaseUrl = normalizeRootUrl(rootUrlOf(buildUrl))
    if (isUsablePublicJenkinsUrl(buildBaseUrl)) {
        return buildBaseUrl
    }

    def jenkinsUrl = normalizeRootUrl(firstNonBlank(env.JENKINS_URL))
    if (isUsablePublicJenkinsUrl(jenkinsUrl)) {
        return jenkinsUrl
    }

    def detectedIp = detectLocalIPv4()
    if (detectedIp) {
        def detectedUrl = rootUrlWithHost(buildUrl, detectedIp)
        echo "Detected public Jenkins URL: ${detectedUrl}"
        return detectedUrl
    }

    echo 'No non-localhost Jenkins URL could be auto-detected; keeping the original Jenkins build URL.'
    return buildBaseUrl
}

String detectLocalIPv4() {
    def candidates = []
    candidates.addAll(localIPv4sFromCommand())

    def seen = []
    for (candidate in candidates) {
        def ip = candidate?.toString()?.trim()
        if (!ip || seen.contains(ip)) {
            continue
        }
        seen.add(ip)
        if (isUsablePublicIPv4(ip)) {
            return ip
        }
        echo "Ignoring non-public Jenkins notification IP candidate: ${ip}"
    }

    return ''
}

List<String> localIPv4sFromCommand() {
    def output = ''
    try {
        output = shOrBatStdout(
            unixScript: '''
                (
                    hostname -I 2>/dev/null || true
                    ip -4 -o addr show scope global 2>/dev/null | awk '{print $4}' | cut -d/ -f1 || true
                    ifconfig 2>/dev/null | awk '/inet / {print $2}' || true
                ) | tr ' ' '\\n' | awk 'NF && !seen[$0]++'
            ''',
            windowsScript: 'ipconfig'
        )
    } catch (Throwable error) {
        echo "Command IPv4 detection failed: ${error.getMessage()}"
    }

    def ips = []
    def matcher = output =~ /\b(?:\d{1,3}\.){3}\d{1,3}\b/
    matcher.each { match ->
        ips.add(match.toString())
    }
    return ips
}

Boolean isUsablePublicJenkinsUrl(String url) {
    def host = hostOf(url)
    if (!host) {
        return false
    }

    def normalizedHost = host.toLowerCase()
    if (normalizedHost == 'localhost' || normalizedHost == '0.0.0.0' || normalizedHost == '::1') {
        return false
    }
    if (normalizedHost.endsWith('.docker.internal')) {
        return false
    }
    if (isIPv4(normalizedHost)) {
        return isUsablePublicIPv4(normalizedHost)
    }
    return true
}

Boolean isUsablePublicIPv4(String ip) {
    if (!isIPv4(ip)) {
        return false
    }

    def parts = ip.tokenize('.').collect { it as int }
    if (parts[0] == 0 || parts[0] == 127 || parts[0] >= 224) {
        return false
    }
    if (parts[0] == 169 && parts[1] == 254) {
        return false
    }
    if (isRunningInDocker() && isLikelyDockerOnlyIPv4(parts)) {
        return false
    }
    return true
}

Boolean isLikelyDockerOnlyIPv4(List<Integer> parts) {
    if (parts[0] == 172 && parts[1] == 17) {
        return true
    }
    if (parts[0] == 192 && parts[1] == 168 && parts[2] == 65) {
        return true
    }
    return false
}

Boolean isRunningInDocker() {
    if (!isUnix()) {
        return false
    }
    return sh(script: 'test -f /.dockerenv', returnStatus: true) == 0
}

Boolean isIPv4(String value) {
    def matcher = value =~ /^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/
    if (!matcher.matches()) {
        return false
    }
    for (part in value.tokenize('.')) {
        def number = part as int
        if (number < 0 || number > 255) {
            return false
        }
    }
    return true
}

String rootUrlWithHost(String sourceUrl, String host) {
    def parts = urlPartsOf(sourceUrl)
    def scheme = firstNonBlank(parts.scheme, 'http')
    def portPart = parts.port ? ":${parts.port}" : ''
    return "${scheme}://${host}${portPart}/"
}

String rootUrlOf(String url) {
    def parts = urlPartsOf(url)
    if (!parts.scheme || !parts.host) {
        return ''
    }

    def portPart = parts.port ? ":${parts.port}" : ''
    return "${parts.scheme}://${parts.host}${portPart}/"
}

String hostOf(String url) {
    return urlPartsOf(url).host ?: ''
}

Map urlPartsOf(String url) {
    def matcher = (url ?: '') =~ /^([A-Za-z][A-Za-z0-9+.-]*):\/\/([^\/:]+)(?::(\d+))?(?:\/.*)?$/
    if (!matcher.matches()) {
        return [scheme: '', host: '', port: '']
    }

    return [
        scheme: matcher[0][1],
        host: matcher[0][2],
        port: matcher[0][3] ?: ''
    ]
}

String normalizeRootUrl(String url) {
    def text = url?.trim()
    if (!text) {
        return ''
    }
    return text.endsWith('/') ? text : "${text}/"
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
    def title = "${keyword} ${stripLeadingKeyword(subject, keyword)}"
    def content = "### ${title}\n${toDingTalkMarkdownLines(message)}"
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

String stripLeadingKeyword(String text, String keyword) {
    def value = text?.trim() ?: ''
    def prefix = keyword?.trim() ?: ''
    if (prefix && value.startsWith(prefix)) {
        return value.substring(prefix.length()).trim()
    }
    return value
}

String toDingTalkMarkdownLines(String message) {
    return (message ?: '')
        .stripIndent()
        .trim()
        .readLines()
        .collect { line -> line.trim() ? "${line}  " : '' }
        .join('\n')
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
