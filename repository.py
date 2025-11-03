import aiosqlite
from models import Character


class CharacterRepository:
    def __init__(self, db_path: str = 'starwars.db'):
        self.db_path = db_path

    async def insert_character(self, character: Character):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('''
                INSERT OR REPLACE INTO characters 
                (id, name, birth_year, eye_color, gender, hair_color, homeworld, mass, skin_color)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                character.id, character.name, character.birth_year,
                character.eye_color, character.gender, character.hair_color,
                character.homeworld, character.mass, character.skin_color
            ))
            await db.commit()

    async def get_character_count(self):
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute('SELECT COUNT(*) FROM characters') as cursor:
                result = await cursor.fetchone()
                return result[0] if result else 0