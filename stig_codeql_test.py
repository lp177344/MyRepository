"""Intentionally insecure fixture for CodeQL testing only.

Do not deploy or use for authentication. No server is started by this file.
"""

from flask import Flask, make_response

app = Flask(__name__)


@app.route('/codeql-test')
def codeql_test():
    response = make_response('CodeQL demonstration only')

    # Intentional findings: insecure, client-exposed, and cross-site cookie.
    response.set_cookie(
        'sessionid',
        value='dummy-test-value',
        secure=False,
        httponly=False,
        samesite='None',
    )
    return response
