import time
import redis
from flask import Flask

app = Flask(__name__)

def get_hit_count():
    retries = 3
    for i in range(retries):
        try:
            cache = redis.Redis(host='redis', port=6379)
            return cache.incr('hits')
        except Exception as e:
            print(f"Erro Redis: {e}")
            time.sleep(1)
    return None


contador_local = 0

@app.route('/')
def hello():
    global contador_local

    count = get_hit_count()

    if count is None:
        contador_local += 1
        count = f"(fallback) {contador_local}"

    return f"Hello World! I have been seen {count} times.\n"
