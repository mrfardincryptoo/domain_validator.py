import re

def is_valid_web3_domain(domain):
    pattern = re.compile(r"^[a-z0-9\-]+\.(eth|base|crypto)$")
    return bool(pattern.match(domain))

print(f"Is 'myname.base' valid: {is_valid_web3_domain('myname.base')}")
print(f"Is 'invalid_domain.com' valid: {is_valid_web3_domain('invalid_domain.com')}")
