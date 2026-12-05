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
            ssh $SSH_OPTS $APP_HOST "mkdir -p $APP_DIR"
            scp $SSH_OPTS app.py requirements.txt $APP_HOST:$APP_DIR/
            ssh $SSH_OPTS $APP_HOST "cd $APP_DIR && python3 -m venv venv && venv/bin/pip install -r requirements.txt && sudo systemctl restart myapp"
          '''
        }
      }
    }
  }
}
