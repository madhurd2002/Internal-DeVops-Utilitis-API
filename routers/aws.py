from fastapi import APIRouter, HTTPException
from services.aws_service import get_bucket_info
from services.aws_service import get_ec2_cost_service

router = APIRouter()

# import pdb;pdb.set_trace()
@router.get("/s3",status_code = 200)
def get_buckets():

    try:
        buckets_info = get_bucket_info()
        return buckets_info
    except Exception as e:
        print ('ERROR',e)
        raise HTTPException(
            status_code=500,
            detail='Internal server error'
        )
    

@router.get("/ec2",status_code = 200)
def get_ec2_cost():

    try:
        ec2_cost = get_ec2_cost_service()
        return ec2_cost

    except Exception as e:
        print ('ERROR',e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )