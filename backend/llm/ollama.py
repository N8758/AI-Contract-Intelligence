import json
import requests


class OllamaClient:

    def __init__(
        self,
        model: str = "llama3.2:3b",
        base_url: str = "http://localhost:11434"
    ):

        self.model = model
        self.base_url = base_url

    def generate(
        self,
        prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 2048
    ):

        payload = {

            "model": self.model,

            "prompt": prompt,

            "stream": False,

            "options": {

                "temperature": temperature,

                "num_predict": max_tokens

            }

        }

        response = requests.post(

            f"{self.base_url}/api/generate",

            json=payload,

            timeout=300

        )

        response.raise_for_status()

        result = response.json()

        return {

            "success": True,

            "model": self.model,

            "response": result.get("response", ""),

            "done": result.get("done", False),

            "total_duration": result.get("total_duration"),

            "prompt_eval_count": result.get("prompt_eval_count"),

            "eval_count": result.get("eval_count")

        }

    def health(self):

        try:

            response = requests.get(

                f"{self.base_url}/api/tags",

                timeout=5

            )

            return response.status_code == 200

        except Exception:

            return False

    def list_models(self):

        response = requests.get(

            f"{self.base_url}/api/tags"

        )

        response.raise_for_status()

        return response.json()

    def pull_model(self, model_name: str):

        payload = {

            "name": model_name

        }

        response = requests.post(

            f"{self.base_url}/api/pull",

            json=payload,

            timeout=600

        )

        response.raise_for_status()

        return response.text


if __name__ == "__main__":

    client = OllamaClient()

    print("Health :", client.health())

    if client.health():

        result = client.generate(

            "Explain Artificial Intelligence in simple words."

        )

        print(result["response"])