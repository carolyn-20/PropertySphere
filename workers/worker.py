"""Simple retry-aware demo worker. Jobs are JSON pushed to Redis list 'ps:jobs'."""
import json, os, time
from redis import Redis
redis=Redis.from_url(os.getenv('REDIS_URL','redis://redis:6379'),decode_responses=True)
while True:
    job=redis.blpop('ps:jobs',timeout=5)
    if not job: continue
    _,payload=job
    try:
        data=json.loads(payload); key=f"ps:job:done:{data['idempotency_key']}"
        if redis.get(key): print('Skip already completed',data.get('type')); continue
        # Demo placeholder for notification/rent-reminder handlers; production integrations belong here.
        print('Processing demo job:',data.get('type'),data.get('payload',{}))
        redis.set(key,'1',ex=86400*30)
    except Exception as exc:
        print('Job failed; logging to dead-letter list:',exc)
        redis.rpush('ps:jobs:dead',payload)
        time.sleep(1)
