import logging
import os
from dotenv import load_dotenv

from web import create_app

DEFAULT_HOST = '127.0.0.1'
DEFAULT_PORT = 5000

WILDCARD_HOST = '0.0.0.0'

app = create_app()

if __name__ != '__main__':
    # Use gunicorn logging
    gunicorn_logger = logging.getLogger('gunicorn.error')
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)

    # Prevent the record from propagating to the root logger
    app.logger.propagate = False

if __name__ == '__main__':
    port = int(os.environ.get('FLASK_PORT', DEFAULT_PORT))
    host = os.environ.get('FLASK_HOST', DEFAULT_HOST)

    if app.debug and host == WILDCARD_HOST:
        raise RuntimeError(
            "Cannot expose the development debugger on all network interfaces."
        )

    app.run(debug=app.debug, host=host, port=port)
