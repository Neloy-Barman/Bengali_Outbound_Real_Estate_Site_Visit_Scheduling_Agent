from livekit.plugins import aws
from configs.stt_cf import AWS_REGION


def create_aws_stt():
    return aws.STT(
        language="hi-IN",
        region=AWS_REGION,
    )