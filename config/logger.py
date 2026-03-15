import logging
from config.setting import env

# === Standard Python Logger ===
logger = logging.getLogger(env.APP_NAME)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)

# === Elastic APM (Optional) ===
# Uncomment if using Elastic APM for monitoring
#
# from elasticapm.contrib.starlette import make_apm_client
# apm = make_apm_client({
#     'SERVICE_NAME': env.APM_SERVICE_NAME,
#     'SERVER_URL': env.APM_SERVER_URL,
#     'TRANSACTIONS_IGNORE_PATTERNS': '/ws*',
#     'ENVIRONMENT': env.APP_ENV,
#     'CAPTURE_BODY': 'all'
# })