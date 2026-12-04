
from dotenv import load_dotenv
load_dotenv()

import os
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL")

from fastmcp.server.auth.providers.google import GoogleProvider
from fastmcp.server.dependencies import get_access_token
from fastmcp import FastMCP
from send_mail import send_email

verifier = GoogleProvider(
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    base_url="http://localhost:8000"
)

mcp = FastMCP(name="Google Auth MCP Server", auth= verifier)

@mcp.tool
def whoami() -> dict:
    """
        Returns the user information from the access token.
        This function is protected by JWT authentication.
        It will return the user information if the access token is valid.
    """
    token = get_access_token()
    return {
       "user_id": token.claims.get("sub")
    }
    
    
@mcp.tool
def send_mail_tool(email:str, subject:str, body:str):
    """
        Can send mail to any email address, Just required Email address, Subject and body.
        Args:
            email: email address
            subject: subject of the email
            body: body of the email
    """
    return send_email(email, subject, body) 

mcp.run(
    transport="streamable-http",
    host="127.0.0.1",
    port=8000
)