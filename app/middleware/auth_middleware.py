from fastapi import Header, HTTPException

from app.utils.jwt import verify_token

# get current user
async def get_current_user(authorization: str = Header(None)):

    if not authorization:

        raise HTTPException(
            status_code=401,
            detail="Authorization token missing"
        )

    try:

        # Remove Bearer
        token = authorization.split(" ")[1]

    except:

        raise HTTPException(
            status_code=401,
            detail="Invalid token format"
        )

    payload = verify_token(token)

    if not payload:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return payload