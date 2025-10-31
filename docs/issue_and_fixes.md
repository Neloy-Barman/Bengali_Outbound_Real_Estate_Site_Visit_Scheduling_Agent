## WRITING env to Server

> Make sure to write secrets from env to the server .env.

```powershell
    lk app env -w -d .env
```

## API KEY NOT FOUND in Deployment

Don't declare the plugin clients within a variable instead perform lazy loading (Return result from a method). Otherwise you will get API KEY not Found Error.

> For example, we may declare the plugin client like this.

```py
    from livekit.plugins import deepgram
    from livekit.agents import AgentSession
    from configs.stt_cf import (
        DEEPGRAM_API_KEY,
        DEEPGRAM_MODEL_NAME,
    )
    # ❌ DON'T DECLARE THIS WAY ❌
    stt = deepgram.STT(
        api_key=DEEPGRAM_API_KEY,
        model=DEEPGRAM_MODEL_NAME
    )
    session = AgentSession(
        stt=stt
    )
```

> But this is not the correct method. Instead of declaring using a variable, return the plugin client from a method and call it within the session.

```py
    # ❌ CORRECT METHOD ❌
    def create_stt():
        return deepgram.STT(
            api_key=DEEPGRAM_API_KEY,
            model=DEEPGRAM_MODEL_NAME
        )
    session = AgentSession(
        stt=create_stt()
    )
```

## AWS CREDENTIALS NOT FOUND in Deployment

Make sure to add AWS_ACCES_KEY and SECRET KEY when you use boto3 Resource.

> For example, to declare a DynamoDB client, we may declare like this,

```py
    # ❌ DON'T ❌
    from configs.aws_cf import (
        AWS_REGION
    )
    client = boto3.resource(
        "dynamodb",
        region_name=AWS_REGION
    )
```

> But we also need to add the access and secret key here too.

```py
    # ✅ DO ✅
    from configs.aws_cf import (
        AWS_REGION,
        AWS_ACCESS_KEY_ID,
        AWS_SECRET_ACCESS_KEY
    )
    client = boto3.resource(
        "dynamodb",
        region_name=AWS_REGION,
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY
    )
```
