# Fresh Rebuild Bootstrap (Option B)
1) apt-get update && apt-get install -y git curl unzip jq python3 python3-venv python3-pip docker.io docker-compose-plugin
2) mkdir -p /srv/middlemanfl /etc/middlemanfl/secrets.d /var/log/middlemanfl && chown -R middleman:middleman /srv/middlemanfl /var/log/middlemanfl && chmod 700 /etc/middlemanfl/secrets.d
3) unzip middlemanfl_factory.zip -d /srv/middlemanfl
4) python3 /srv/middlemanfl/bin/new_service.py
5) Fill /srv/middlemanfl/configs/<service>.yaml and add secrets to /etc/middlemanfl/secrets.d/
6) Deploy edge canary; promote on green.
