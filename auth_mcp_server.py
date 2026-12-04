
JWT_SECRET_KEY = "867a1cee-b8e2-411c-8b95-50694dd3e1ee"
JWT_ALGO = "HS256"
JWT_EXPIRE_HOURS = 1
JWT_ISSUER = "http://localhost:8001"
JWT_AUDIENCE = "my-mcp-server"

from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import JWTVerifier
from fastmcp.server.dependencies import get_access_token

verifier = JWTVerifier(
    public_key=JWT_SECRET_KEY,
    algorithm=JWT_ALGO,
    issuer=JWT_ISSUER,
    audience=JWT_AUDIENCE
)

mcp = FastMCP(name="Secure MCP Server", auth=verifier)

@mcp.tool
def whoami() -> dict:
    """
        Returns the user information from the access token.
        This function is protected by JWT authentication.
        It will return the user information if the access token is valid.
    """
    token = get_access_token()
    return {
        "user_id" : token.client_id,
        "email" : token.claims.get("email"),
        "issued_at" : token.claims.get("iat"),
        "expires_at" : token.claims.get("exp"),
    }
    
    
mcp.run(transport="streamable-http")