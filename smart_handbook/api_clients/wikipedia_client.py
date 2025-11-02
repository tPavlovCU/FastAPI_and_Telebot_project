import requests


class WikipediaClient:
    """
    Клиент для взаимодействия с Wikipedia API.
    """
    lang = 'ru'
    BASE_URL = f"https://{lang}.wikipedia.org/w/api.php"

    HEADERS = {
        "User-Agent": "Mozilla/5.0"
    }


    def _make_request(self, params, url: str | None = None):
        """
        Внутренний метод для выполнения запроса к Wikipedia API.
        """
        try:
            response = requests.get(url=url, params=params, headers=self.HEADERS)
            return response.json()
        except requests.exceptions.RequestException as e:
            print('Ошибка при запросе', e)
            response = requests.get(url=url, params=params, headers=self.HEADERS)
            return None


    def get_summary(self, term, lang="ru", chars=500):
        """
        Получает краткое содержание статьи из Wikipedia по заданному термину.

        Args:
            term: Термин для поиска.
            lang: Язык Wikipedia (например, 'ru' для русской, 'en' для английской).
            chars: Максимальное количество символов в кратком содержании.

        Returns:
            Краткое содержание статьи или None, если статья не найдена или произошла ошибка.
        """
        try:
            BASE_URL = f"https://{lang}.wikipedia.org/w/api.php"
            params = {
                "action": "query",
                "format": "json",
                "titles": term,
                "prop": "extracts",
                "exintro": True,
                "explaintext": True,
                "redirects": 1
            }
            response = self._make_request(params, BASE_URL)
            key_id = list(response["query"]["pages"].keys())[0]
            try:
                 answer = response["query"]["pages"][key_id]["extract"]#[:chars - 1]
            except:
                print('Ошибка значения')
                return None
            return answer
        except:
            print("Ошибка получения краткой статьи")
            return None

    def get_full_article(self, term, lang="ru"):
        """
        Получает полный текст статьи из Wikipedia по заданному термину.

        Args:
            term: Термин для поиска.
            lang: Язык Wikipedia.
        Returns:
            Полный текст статьи или None.
        """
        try:
            BASE_URL = f"https://{lang}.wikipedia.org/w/api.php"
            params = {
                "action": "query",
                "format": "json",
                "titles": term,
                "prop": "extracts",
                "explaintext": True,
                "redirects": 1
            }
            response = self._make_request(params, BASE_URL)
            key_id = list(response["query"]["pages"].keys())[0]
            answer = response["query"]["pages"][key_id]["extract"]
            return answer
        except:
            response = self._make_request(params, BASE_URL)
            print("ошибка получения полной статьи")
            return None

    def get_article_url(self, term: str, lang="ru"):
        """
        Получает прямую ссылку на статью Wikipedia по заданному термину.

        Args:
            term: Термин для поиска.
            lang: Язык Wikipedia.

        Returns:
            URL статьи или None.
        """
        BASE_URL = f"https://{lang}.wikipedia.org/wiki/{term}"
        return BASE_URL

