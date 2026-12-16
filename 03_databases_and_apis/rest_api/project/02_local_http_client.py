"""Actual local HTTP lab: pagination, query parameters, retry and errors.

Uses only stdlib and binds a temporary server to 127.0.0.1.
No public APIs, tokens or internet requests. The fixture exposes
a tiny GET endpoint and a deliberately transient 503 response.
The retry policy is intentionally scoped to read-only GET.
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import urlencode, urlsplit, parse_qs
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from time import sleep

class Fixture(BaseHTTPRequestHandler):
    transient_calls = 0

    def log_message(self, *args):
        pass

    def respond(self, status, data, retry_after=None):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if retry_after is not None:
            self.send_header("Retry-After", str(retry_after))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlsplit(self.path)
        if parsed.path == "/temporary":
            type(self).transient_calls += 1
            if type(self).transient_calls == 1:
                self.respond(503, {"code":"unavailable"}, retry_after=0)
            else:
                self.respond(200, {"ok":True})
            return
        if parsed.path != "/items":
            self.respond(404, {"code":"not_found"})
            return
        params = parse_qs(parsed.query)
        try:
            after = int(params.get("after",["0"])[0])
            limit = int(params.get("limit",["2"])[0])
            if not 0 <= after <= 5 or not 1 <= limit <= 3:
                raise ValueError
        except ValueError:
            self.respond(400, {"code":"invalid_page"})
            return
        page = [{"id":i,"name":f"item-{i}"} for i in range(after+1, min(after+limit,5)+1)]
        next_cursor = page[-1]["id"] if page and page[-1]["id"] < 5 else None
        self.respond(200, {"items":page,"next_cursor":next_cursor})

def get_json(base, path, params=None, attempts=3, pause=sleep):
    if attempts < 1:
        raise ValueError("attempts must be positive")
    url = base + path + ("?" + urlencode(params) if params else "")
    request = Request(url, headers={"Accept":"application/json"})
    for attempt in range(attempts):
        try:
            with urlopen(request, timeout=2) as response:
                if response.headers.get_content_type() != "application/json":
                    raise ValueError("Expected JSON response")
                payload = response.read(65537)
                if len(payload) > 65536:
                    raise ValueError("Response too large for this lab")
                return json.loads(payload)
        except HTTPError as error:
            try:
                if error.code not in (429,502,503,504) or attempt == attempts-1:
                    raise
                retry_after = error.headers.get("Retry-After")
                delay = min(0.1 * 2**attempt, 1.0)
                # This small lab accepts delta-seconds only. Production
                # clients also handle HTTP-date, jitter and total deadlines.
                if retry_after and retry_after.isdecimal():
                    requested = int(retry_after)
                    if requested > 2:
                        raise
                    delay = max(delay, requested)
            finally:
                error.close()
            pause(delay)

def list_all(base):
    cursor = 0
    seen = set()
    output = []
    for _ in range(10):  # guard against buggy/unbounded pagination
        data = get_json(base, "/items", {"after":cursor,"limit":2})
        if not isinstance(data, dict) or not isinstance(data.get("items"),list):
            raise ValueError("Invalid response schema")
        for item in data["items"]:
            if not isinstance(item,dict) or type(item.get("id")) is not int:
                raise ValueError("Invalid item")
            if item["id"] in seen:
                raise ValueError("Duplicate ID across pages")
            seen.add(item["id"])
            output.append(item)
        following = data["next_cursor"]
        if following is None:
            return output
        if type(following) is not int or following <= cursor:
            raise ValueError("Non-advancing cursor")
        cursor = following
    raise ValueError("Page limit reached")

def main():
    Fixture.transient_calls = 0
    with ThreadingHTTPServer(("127.0.0.1",0),Fixture) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            assert [item["id"] for item in list_all(base)] == [1,2,3,4,5]
            pauses = []
            assert get_json(base,"/temporary",pause=pauses.append) == {"ok":True}
            assert len(pauses) == 1 and Fixture.transient_calls == 2
            for path,params,code in [("/missing",None,404),("/items",{"limit":0},400)]:
                try:
                    get_json(base,path,params)
                except HTTPError as error:
                    assert error.code == code
                else:
                    raise AssertionError("Expected HTTP error")
        finally:
            server.shutdown()
            thread.join(timeout=3)
    print("Local HTTP client checks passed")

if __name__ == "__main__":
    main()
