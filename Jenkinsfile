pipeline {
    agent {
        docker {
            image 'mcr.microsoft.com/playwright/python:v1.42.0-jammy'
            args '--ipc=host'
            reuseNode true
        }
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    parameters {
        booleanParam(
            name: 'RUN_UI',
            defaultValue: true,
            description: '是否执行 UI 用例。关闭后只跑 API 测试。'
        )
        string(
            name: 'PYTHON_BIN',
            defaultValue: 'python',
            description: 'Docker 容器中的 Python 命令，默认使用 python'
        )
    }

    environment {
        VENV_DIR = '.venv'
        REPORT_DIR = 'reports'
        ALLURE_RESULTS = 'reports/temp_json'
        JUNIT_REPORT = 'reports/junit.xml'
        SERVER_PID_FILE = '.server.pid'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    set -eux
                    ${PYTHON_BIN} -m venv ${VENV_DIR}
                    . ${VENV_DIR}/bin/activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                    mkdir -p ${REPORT_DIR} logs
                '''
            }
        }

        stage('Start Shop Server') {
            steps {
                sh '''
                    set -eux
                    . ${VENV_DIR}/bin/activate
                    nohup python -m uvicorn shop_app.main:app --host 127.0.0.1 --port 8000 > logs/jenkins_server.log 2>&1 &
                    echo $! > ${SERVER_PID_FILE}
                    python - <<'PY'
import sys
import time
from urllib.request import urlopen

url = "http://127.0.0.1:8000/api/products"
last_error = None

for _ in range(20):
    try:
        with urlopen(url, timeout=3) as resp:
            if resp.status == 200:
                sys.exit(0)
    except Exception as exc:
        last_error = exc
        time.sleep(2)

print(f"Shop server failed to start: {last_error}", file=sys.stderr)
sys.exit(1)
PY
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    set -eux
                    . ${VENV_DIR}/bin/activate

                    if [ "${RUN_UI}" = "true" ]; then
                      pytest --junitxml=${JUNIT_REPORT}
                    else
                      pytest testcases/api --junitxml=${JUNIT_REPORT}
                    fi
                '''
            }
        }
    }

    post {
        always {
            script {
                if (fileExists(env.SERVER_PID_FILE)) {
                    sh '''
                        set +e
                        kill $(cat ${SERVER_PID_FILE}) >/dev/null 2>&1 || true
                    '''
                }
            }

            archiveArtifacts artifacts: 'reports/**, logs/**', allowEmptyArchive: true
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
        }

        success {
            script {
                if (fileExists(env.ALLURE_RESULTS)) {
                    allure includeProperties: false, jdk: '', results: [[path: env.ALLURE_RESULTS]]
                }
            }
        }
    }
}
