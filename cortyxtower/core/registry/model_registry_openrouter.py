import os
import time
import requests
import traceback
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[3] / ".env"
load_dotenv(env_path)



class OpenRouterModelRegistry:
    """
    DEBUG VERSION
    - Logs every step
    - Shows API key state
    - Shows HTTP status
    - Shows model count
    - Shows caller
    - Auto-invalidates cache if empty or invalid
    """

    MODELS_URL = "https://openrouter.ai/api/v1/models"
    CACHE_TTL = 60 * 60 * 24  # 24 hours

    def __init__(self):
        self.cache_timestamp = 0
        self.cached_models = []
        self.cached_free_models = []
        self.cached_best_model = None

        print("\n[REGISTRY] Initialized OpenRouterModelRegistry")
        print("[REGISTRY] Caller:", "".join(traceback.format_stack(limit=2)))

    # ---------------------------------------------------------
    # Public API
    # ---------------------------------------------------------
    def get_best_free_model(self):
        print("\n[REGISTRY] get_best_free_model() called")

        if self.cached_best_model and not self._cache_expired():
            print("[REGISTRY] Returning cached best model:", self.cached_best_model)
            return self.cached_best_model

        models = self._fetch_models()
        free_models = self._filter_free(models)

        print(f"[REGISTRY] Free models found: {len(free_models)}")

        if not free_models:
            print("[REGISTRY] WARNING: No free models found — using fallback default")
            self.cached_best_model = "google/gemma-2-9b-it"
            return self.cached_best_model

        free_models_sorted = sorted(
            free_models,
            key=lambda m: m.get("context_length", 0),
            reverse=True
        )

        best = free_models_sorted[0]["id"]
        print("[REGISTRY] Best free model selected:", best)

        self.cached_best_model = best
        return best

    def list_free_models(self):
        print("\n[REGISTRY] list_free_models() called")

        if self.cached_free_models and not self._cache_expired():
            print("[REGISTRY] Returning cached free models:", len(self.cached_free_models))
            return self.cached_free_models

        models = self._fetch_models()
        free_models = self._filter_free(models)

        print("[REGISTRY] Free models after filtering:", len(free_models))

        # AUTO‑INVALIDATE CACHE IF EMPTY
        if len(free_models) == 0:
            print("[REGISTRY] WARNING: Free model list is EMPTY → invalidating cache")
            self._invalidate_cache()

        self.cached_free_models = free_models
        return free_models

    # ---------------------------------------------------------
    # Internal helpers
    # ---------------------------------------------------------
    def _cache_expired(self):
        expired = (time.time() - self.cache_timestamp) > self.CACHE_TTL
        print(f"[REGISTRY] Cache expired? {expired}")
        return expired

    def _invalidate_cache(self):
        print("[REGISTRY] INVALIDATING CACHE")
        self.cached_models = []
        self.cached_free_models = []
        self.cached_best_model = None
        self.cache_timestamp = 0

    def _fetch_models(self):
        print("\n[REGISTRY] _fetch_models() called")

        if self.cached_models and not self._cache_expired():
            print("[REGISTRY] Returning cached model list:", len(self.cached_models))
            return self.cached_models

        api_key = os.getenv("OPENROUTER_API_KEY")
        print("[REGISTRY] API key loaded:", "YES" if api_key else "NO")

        headers = {
            "Authorization": f"Bearer {api_key}",
            "HTTP-Referer": "https://cortyxtower.local",
            "X-Title": "CortyxTower"
        }

        try:
            resp = requests.get(self.MODELS_URL, headers=headers, timeout=10)
            print("[REGISTRY] HTTP status:", resp.status_code)
            print("[REGISTRY] RAW RESPONSE:", resp.text[:500], "...")

            resp.raise_for_status()
            data = resp.json()
            models = data.get("data", [])

            print("[REGISTRY] Parsed model count:", len(models))

            # AUTO‑INVALIDATE IF EMPTY
            if len(models) == 0:
                print("[REGISTRY] WARNING: Model list EMPTY → invalidating cache")
                self._invalidate_cache()

        except Exception as e:
            print("[REGISTRY] ERROR while fetching models:", str(e))
            traceback.print_exc()
            models = []
            self._invalidate_cache()

        self.cached_models = models
        self.cache_timestamp = time.time()
        return models

    def _filter_free(self, models):
        print("[REGISTRY] Filtering free models…")

        free = []
        for m in models:
            pricing = m.get("pricing")
            billing = m.get("billing", {})
            tpd = m.get("tokens_per_dollar", {})

            # 1) billing-based free detection
            if billing.get("type") in ("free", "trial", "global-free"):
                free.append(m)
                continue

            # 2) tokens_per_dollar null → free
            if (
                    isinstance(tpd, dict)
                    and tpd.get("prompt") is None
                    and tpd.get("completion") is None
            ):
                free.append(m)
                continue

            # 3) no pricing field at all → often free
            if pricing is None:
                free.append(m)
                continue

            # 4) legacy pricing detection
            if (
                    isinstance(pricing, dict)
                    and pricing.get("prompt") == 0
                    and pricing.get("completion") == 0
            ):
                free.append(m)
                continue

        print("[REGISTRY] Free models found:", len(free))
        return free
