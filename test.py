
import inspect

from fastmcp.server.auth.providers.google import GoogleProvider

print("GoogleProvider constructor:")
print(inspect.signature(GoogleProvider))

print("\nGoogleProvider discovery method:")
print(inspect.signature(GoogleProvider.get_well_known_routes))