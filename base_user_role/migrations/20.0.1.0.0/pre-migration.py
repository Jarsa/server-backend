# Copyright 2026 Jarsa
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).


def migrate(cr, version):
    """Give ``ir_ui_view.visibility`` a database default before the views load.

    ``website`` (20.0) makes ``visibility`` required, so on an upgraded
    database the column is NOT NULL. This module depends only on ``base``, so
    during an upgrade it is loaded before ``website``: the ORM does not know
    the field yet and inserts the new 20.0 wizard views without it, which
    violates the constraint. A column default equal to the field default lets
    those inserts pass; ``website`` keeps managing the field as before.
    """
    if not version:
        return
    cr.execute(
        """
        SELECT 1
          FROM information_schema.columns
         WHERE table_schema = current_schema()
           AND table_name = 'ir_ui_view'
           AND column_name = 'visibility'
        """
    )
    if cr.fetchone():
        cr.execute(
            "ALTER TABLE ir_ui_view ALTER COLUMN visibility SET DEFAULT 'public'"
        )
