"""One non-streaming Tokana chat request. Run only on a trusted machine."""
import json
import os
import sys
import urllib.error
import urllib.request

def main():
    key = os.getenv("TOKANA_KEY", "").strip()
    model = os.getenv("TOKANA_MODEL", "").strip()
    if not key or not model:
        sys.exit("Set TOKANA_KEY and TOKANA_MODEL first.")
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": "در یک جمله بگو توکن چیست."}],
        "max_tokens": 128,
    }
    request = urllib.request.Request(
        "https://tokana.ir/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    try:
        # Keep the authorization header on the original HTTPS endpoint.
        client = urllib.request.build_opener(NoRedirect)
        with client.open(request, timeout=60) as response:
            answer = json.load(response)["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as error:
        sys.exit(f"HTTP {error.code}")
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        sys.exit("Network error or unexpected response. Check usage before retrying.")
    if not isinstance(answer, str) or not answer.strip():
        sys.exit("No text returned. Check the model and output limit.")
    print(answer)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

if __name__ == "__main__":
    main()
