## User Authentication Module
## ===========================

### BEGIN validate_token
def validate_token(token):
    if not token:
        raise AuthError("Missing token")
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    if payload["exp"] < time.time():
        raise AuthError("Token expired")
    return payload
### END validate_token

### BEGIN create_session
def create_session(user_id, ip_address):
    session_id = uuid4().hex
    redis.setex(f"session:{session_id}", 3600, json.dumps({
        "user_id": user_id,
        "ip": ip_address,
        "created": time.time()
    }))
    return session_id
### END create_session

### BEGIN check_permissions
def check_permissions(user, resource, action):
    roles = get_user_roles(user.id)
    for role in roles:
        if role.allows(resource, action):
            return True
    audit_log.warning(f"Denied: user={user.id} resource={resource} action={action}")
    return False
### END check_permissions

### BEGIN rate_limiter
class RateLimiter:
    def __init__(self, max_requests=100, window=60):
        self.max_requests = max_requests
        self.window = window
        self.store = {}

    def is_allowed(self, client_id):
        now = time.time()
        key = f"rate:{client_id}"
        requests = self.store.get(key, [])
        requests = [t for t in requests if now - t < self.window]
        if len(requests) >= self.max_requests:
            return False
        requests.append(now)
        self.store[key] = requests
        return True
### END rate_limiter

### BEGIN password_hasher
def hash_password(password):
    salt = os.urandom(32)
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)
    return base64.b64encode(salt + key).decode()

def verify_password(password, stored_hash):
    decoded = base64.b64decode(stored_hash.encode())
    salt = decoded[:32]
    stored_key = decoded[32:]
    new_key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)
    return hmac.compare_digest(stored_key, new_key)
### END password_hasher

<<<<<<< HEAD
OAUTH_PROVIDER = "google"
OAUTH_SCOPE = "openid email profile"
=======
OAUTH_PROVIDER = "github"
OAUTH_SCOPE = "read:user user:email"
>>>>>>> feature/github-oauth
