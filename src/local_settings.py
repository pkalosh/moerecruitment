DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',

        'NAME': 'moerecruitment_db',
        #'NAME': 'makueni_db',
        'USER':'root',
        'PASSWORD':'Password123!',
        # 'PASSWORD':'dorcas88',
        'HOST':'localhost',
    }
}

SECRET_KEY = 'd6sc!2(77urzfm4e2hpny*vjkhrxu^sf^9vx&52fy)*b3zt*4%'

DEBUG = True

MAILER_EMAIL_MAX_BATCH = None  # integer or None
MAILER_EMAIL_MAX_DEFERRED = None  # integer or None
MAILER_EMAIL_THROTTLE = 0  # passed to time.sleep()

EMAIL_BACKEND = 'mailer.backend.DbBackend'
EMAIL_HOST = 'smtp.google.com'
EMAIL_PORT = 587 #TLS or 465 SSL
EMAIL_HOST_USER = 'recruitment@education.go.ke'
EMAIL_HOST_PASSWORD = 'KenyaElimu2021@!'#'@#RECRUITMOE'
DEFAULT_FROM_EMAIL='recruitment@education.go.ke'
EMAIL_USE_TLS = True #_USE_SSL

