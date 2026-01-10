from fastapi.security import OAuth2PasswordBearer

# OAuth2 scheme to extract bearer token from Authorization header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
"""
OAuth2PasswordBearer is a dependency class that extracts the token from the
`Authorization` header using the Bearer scheme.

- `tokenUrl="token"` refers to the route where the client will obtain the access token.
  (e.g., via a POST request to `/token` with username and password).

This is typically used as a `Depends()` argument in protected routes to access the token.
"""
