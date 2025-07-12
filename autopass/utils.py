import os
import shutil
from requests import Session

def del_profile(directory_path):
    if os.path.exists(directory_path) and os.path.isdir(directory_path):
        try:
            shutil.rmtree(directory_path)
            print(f"Directory '{directory_path}' and its contents deleted successfully.")
        except OSError as e:
            print(f"Error deleting directory '{directory_path}': {e}")
    else:
        print(f"Directory '{directory_path}' does not exist.")




class RotatingSession:
    def __init__(self, max_requests=50, **session_kwargs):
        """
        Args:
            max_requests (int): Max number of requests before rotating the session.
            session_kwargs: Optional arguments for requests.Session() or default request options.
                            Example: headers, proxies, auth, etc.
        """
        self.max_requests = max_requests
        self.session_kwargs = session_kwargs
        self.request_count = 0
        self._new_session()

    def _new_session(self):
        """Create a new requests.Session and apply session-wide settings."""
        if hasattr(self, 'session'):
            self.session.close()
        self.session = Session()
        self.session.headers.update(self.session_kwargs.get("headers", {}))

        # Apply session-level settings like headers, proxies, etc.
        for key in ['proxies', 'auth', 'cookies', 'cert', 'verify']:
            if key in self.session_kwargs:
                setattr(self.session, key, self.session_kwargs[key])

        self.request_count = 0

    def request(self, method, url, **kwargs):
        """Perform a request, rotating the session if needed."""
        if self.request_count >= self.max_requests:
            self._new_session()

        self.request_count += 1

        # Merge default timeout if provided globally
        if "timeout" not in kwargs and "timeout" in self.session_kwargs:
            kwargs["timeout"] = self.session_kwargs["timeout"]

        return self.session.request(method, url, **kwargs)

    def get(self, url, **kwargs): return self.request("GET", url, **kwargs)
    def post(self, url, **kwargs): return self.request("POST", url, **kwargs)
    def put(self, url, **kwargs): return self.request("PUT", url, **kwargs)
    def delete(self, url, **kwargs): return self.request("DELETE", url, **kwargs)
    def close(self): self.session.close()
    def new(self): self._new_session()

