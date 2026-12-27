"""Committed, immutable revisions of reusable parametric building designs."""

from extensions import db


class BuildingRecipeRevision(db.Model):
    __tablename__ = "building_recipe_revisions"

    tenant = db.Column(db.String(64), primary_key=True)
    recipe_id = db.Column(db.String(32), primary_key=True)
    version = db.Column(db.Integer, primary_key=True)
    payload = db.Column(db.JSON, nullable=False)
    created = db.Column(db.DateTime(timezone=True), nullable=False)

    def as_item(self):
        return dict(self.payload, id=self.recipe_id, version=self.version, builtin=False)
