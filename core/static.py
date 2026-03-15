SEEDER = """🌱 Seeder Command Guide 🌱

This tool populates the database or search index with initial data.
Use it after setting up a new environment or when data sources are updated.

-----------------------------------------------------------------------
COMMANDS:
-----------------------------------------------------------------------
  invoke db:seed
    Runs the seeder for configuration in the config.
    
  invoke db
    Shows this help message.

-----------------------------------------------------------------------
CURRENT CONFIGURATION SEEDER THAT GONNA BE RUN:
-----------------------------------------------------------------------
{config}
"""

MIGRATION = """🔄 Migration Command Guide 🔄

This tool manages database schema changes through migrations.
Make sure for every <database>Db.py file have a SYNC_DB_URL
And Table Model in app/models are using declarative_base from 
the designated database config.

-----------------------------------------------------------------------
COMMANDS:
-----------------------------------------------------------------------
  invoke migrate:build --msg "description" [--branch branch_name] [--engine engine_name]
    Creates a new migration script with the given description.

  invoke migrate:upgrade [--engine engine_name]
    Applies all pending migrations to update the database schema.
    
  invoke migrate:downgrade
    Reverts the last applied migration.
    
  invoke migrate:history
    Shows the history of applied migrations.

  invoke migrate:check
    Shows the diff between current DB schema and project models.

  invoke migrate:current
    Shows the current migration version.

  invoke migrate:reset [--engine engine_name]
    Cleans version history and the migrations/versions directory.

  invoke migrate:fresh [--disable-downgrade]
    Resets migration history and starts a new version.

  invoke migrate
    Shows this help message.

-----------------------------------------------------------------------
EXAMPLE WORKFLOW:
-----------------------------------------------------------------------
1. Create a new migration:
   > invoke migrate:build --msg "add email column"

2. Review the generated script in migrations/versions/

3. Apply the migration:
   > invoke migrate:upgrade

4. Rollback if needed:
   > invoke migrate:downgrade

5. Check migration status:
   > invoke migrate:history

Or auto upgrade (single script):
   > invoke migrate:fresh
"""