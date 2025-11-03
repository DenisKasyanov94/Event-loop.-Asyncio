import asyncio
import aiohttp
from tqdm import tqdm
from api_client import SWAPIClient
from repository import CharacterRepository


class DataLoader:
    def __init__(self):
        self.api_client = SWAPIClient()
        self.repository = CharacterRepository()

    async def load_data_with_progress(self, max_id: int = 100):
        print("Starting Star Wars data migration...")
        print(f"Target characters: {max_id}")

        characters = []
        async with aiohttp.ClientSession() as session:
            tasks = []
            for i in range(1, max_id + 1):
                task = self.api_client.get_character(session, i)
                tasks.append(task)

            for future in tqdm(asyncio.as_completed(tasks),
                               total=len(tasks),
                               desc="Fetching characters"):
                character = await future
                if character:
                    characters.append(character)

        print(f"Successfully fetched {len(characters)} characters")

        print("Saving to database...")
        for character in tqdm(characters, desc="Saving to DB"):
            await self.repository.insert_character(character)

        count = await self.repository.get_character_count()
        print("Migration completed!")
        print(f"Total characters in database: {count}")


async def main():
    try:
        loader = DataLoader()
        await loader.load_data_with_progress(max_id=100)
    except Exception as e:
        print(f"Error during migration: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())