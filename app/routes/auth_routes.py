from fastapi import APIRouter
from app.models.otp_model import OTP
from app.models.user_model import User

from app.utils.otp import generate_otp
from app.utils.jwt import create_token

from app.schemas.auth_schema import PhoneRequest, OTPVerify

router = APIRouter(prefix="/auth")


@router.post("/send-otp")
async def send_otp(data: PhoneRequest):

    otp = generate_otp()

    await OTP(phone=data.phone, otp=otp).insert()

    return {
        "success": True,
        "otp": otp   # testing only
    }


@router.post("/verify-otp")
async def verify_otp(data: OTPVerify):

    record = await OTP.find_one(OTP.phone == data.phone)

    if not record or record.otp != data.otp:
        return {"success": False, "message": "Invalid OTP"}

    user = await User.find_one(User.phone == data.phone)

    if not user:
        user = User(phone=data.phone, is_verified=True)
        await user.insert()

    token = create_token({"phone": data.phone})

    return {
        "success": True,
        "token": token
    }