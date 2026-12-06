pipeline {
  agent any
  environment {
    APP_HOST = 'ubuntu@<APP_PRIVATE_IP>'
    APP_DIR  = '/home/ubuntu/app'
    SSH_OPTS = '-o StrictHostKeyChecking=no'
  }
  stages {
    stage('Test') {
      steps {
        sh '''
          python3 -m venv venv
          . venv/bin/activate
          pip install -r requirements.txt
          pytest -q
        '''
      }
    }
    stage('Deploy') {
      steps {
        sshagent(['app-server-key']) {
          sh '''
            tar czf /tmp/app.tgz --exclude=venv --exclude=.git --exclude=__pycache__ --exclude=.pytest_cache .
            scp $SSH_OPTS /tmp/app.tgz $APP_HOST:/tmp/app.tgz
            ssh $SSH_OPTS $APP_HOST "mkdir -p $APP_DIR && tar xzf /tmp/app.tgz -C $APP_DIR && cd $APP_DIR && python3 -m venv venv && venv/bin/pip install -r requirements.txt && sudo systemctl restart myapp"
          '''
        }
      }
    }
  }
}