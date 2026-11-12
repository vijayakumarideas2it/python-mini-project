from config.redis_client import redis_client
import json

RESERVE_STOCK_SCRIPT = """
local stock = redis.call('GET', KEYS[1])

if not stock then
    return -1
end

if tonumber(stock) <= 0 then
    return 0
end

return redis.call('DECR', KEYS[1])
"""

reserve_stock_script = redis_client.register_script(
    RESERVE_STOCK_SCRIPT
)

def reserve_stock(product_id):
    stock_key = f"flashsale:product:{product_id}:stock"

    remaining_stock = reserve_stock_script(
        keys=[stock_key],
        args=[],
    )

    if remaining_stock == -1:
        return "NOT_INITIALIZED"

    if remaining_stock == 0:
        return "SOLD_OUT"

    return remaining_stock


# Atomically reserve stock or enqueue the request.
RESERVE_OR_WAIT_SCRIPT = """
local stock = redis.call('GET', KEYS[1])

if not stock then
    return {-1, 0}
end

if tonumber(stock) <= 0 then
    redis.call('RPUSH', KEYS[2], ARGV[1])
    return {0, 0}
end

local remaining = redis.call('DECR', KEYS[1])
return {1, remaining}
"""

reserve_or_wait_script = redis_client.register_script(
    RESERVE_OR_WAIT_SCRIPT
)


def reserve_or_wait(product_id, purchase):
    stock_key = f"flashsale:product:{product_id}:stock"
    waiting_key = f"purchase_queue:waiting:{product_id}"

    outcome = reserve_or_wait_script(
        keys=[stock_key, waiting_key],
        args=[json.dumps(purchase)],
    )

    state, remaining_stock = outcome

    if state == -1:
        return "NOT_INITIALIZED", None

    if state == 0:
        return "WAITLISTED", None

    return "RESERVED", remaining_stock


# Release a failed reservation and immediately promote
# the next FIFO request, if one exists.
RELEASE_AND_PROMOTE_SCRIPT = """
local stock = redis.call('GET', KEYS[1])

if not stock then
    return {-2, '', 0}
end

-- Prevent the same failed payment from releasing stock twice.
local claimed = redis.call(
    'SET', KEYS[3], '1', 'NX', 'EX', 86400
)

if not claimed then
    return {-1, '', tonumber(stock)}
end

-- Return the failed user's reserved item.
redis.call('INCR', KEYS[1])

-- Select the oldest waiting request.
local next_purchase = redis.call('LPOP', KEYS[2])

if next_purchase then
    -- Transfer the released item to the next user.
    local remaining = redis.call('DECR', KEYS[1])
    return {1, next_purchase, remaining}
end

-- No waiting users: stock remains available.
local available = redis.call('GET', KEYS[1])
return {1, '', tonumber(available)}
"""

release_and_promote_script = redis_client.register_script(
    RELEASE_AND_PROMOTE_SCRIPT
)


def release_and_promote(product_id, failed_request_id):
    stock_key = f"flashsale:product:{product_id}:stock"
    waiting_key = f"purchase_queue:waiting:{product_id}"
    processed_key = (
        f"purchase_payment_processed:{failed_request_id}"
    )

    outcome = release_and_promote_script(
        keys=[stock_key, waiting_key, processed_key],
        args=[],
    )

    state, next_payload, remaining_stock = outcome

    if state == -2:
        return "NOT_INITIALIZED", None, None

    if state == -1:
        return "ALREADY_PROCESSED", None, remaining_stock

    if not next_payload:
        return "RELEASED", None, remaining_stock

    if isinstance(next_payload, bytes):
        next_payload = next_payload.decode("utf-8")

    next_purchase = json.loads(next_payload)

    return "PROMOTED", next_purchase, remaining_stock



