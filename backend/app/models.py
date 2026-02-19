from sqlmodel import Field, Relationship, SQLModel


class Manufacturer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=200, unique=True)
    country: str = Field(default="", max_length=100)
    founded_year: int | None = None
    website: str = Field(default="", max_length=500)

    trains: list["Train"] = Relationship(back_populates="manufacturer")


class Operator(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=200, unique=True)
    country: str = Field(default="", max_length=100)
    logo_url: str = Field(default="", max_length=500)

    trains: list["Train"] = Relationship(back_populates="operator")


class Train(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=200)
    description: str = Field(default="")
    image_url: str = Field(default="", max_length=500)
    year_introduced: int | None = None
    top_speed_kmh: int | None = None
    number_built: int | None = None
    train_type: str = Field(default="", max_length=100)

    manufacturer_id: int | None = Field(default=None, foreign_key="manufacturer.id")
    operator_id: int | None = Field(default=None, foreign_key="operator.id")

    manufacturer: Manufacturer | None = Relationship(back_populates="trains")
    operator: Operator | None = Relationship(back_populates="trains")
