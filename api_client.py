import aiohttp
from models import Character


class SWAPIClient:
    def __init__(self, base_url: str = "https://www.swapi.tech/api"):
        self.base_url = base_url
        self.timeout = aiohttp.ClientTimeout(total=30)

    async def get_character(self, session: aiohttp.ClientSession, character_id: int):
        url = f"{self.base_url}/people/{character_id}"

        try:
            async with session.get(url, timeout=self.timeout) as response:
                if response.status == 200:
                    data = await response.json()

                    if 'result' in data and 'properties' in data['result']:
                        props = data['result']['properties']

                        return Character(
                            id=character_id,
                            name=props.get('name', 'Unknown'),
                            birth_year=props.get('birth_year', 'Unknown'),
                            eye_color=props.get('eye_color', 'Unknown'),
                            gender=props.get('gender', 'Unknown'),
                            hair_color=props.get('hair_color', 'Unknown'),
                            homeworld=props.get('homeworld', 'Unknown'),
                            mass=props.get('mass', 'Unknown'),
                            skin_color=props.get('skin_color', 'Unknown')
                        )

                elif response.status == 404:
                    return None
                else:
                    print(f"HTTP {response.status} for character {character_id}")
                    return None

        except Exception as e:
            print(f"Error fetching character {character_id}: {e}")
            return None