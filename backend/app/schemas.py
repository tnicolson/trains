from sqlmodel import SQLModel


class ManufacturerIn(SQLModel):
    name: str
    country: str = ""
    founded_year: int | None = None
    website: str = ""


class ManufacturerOut(ManufacturerIn):
    id: int


class OperatorIn(SQLModel):
    name: str
    country: str = ""
    logo_url: str = ""


class OperatorOut(OperatorIn):
    id: int


class TrainIn(SQLModel):
    name: str
    description: str = ""
    image_url: str = ""
    year_introduced: int | None = None
    top_speed_kmh: int | None = None
    number_built: int | None = None
    train_type: str = ""
    manufacturer_id: int | None = None
    operator_id: int | None = None


class TrainOut(SQLModel):
    id: int
    name: str
    description: str
    image_url: str
    year_introduced: int | None
    top_speed_kmh: int | None
    number_built: int | None
    train_type: str
    manufacturer: ManufacturerOut | None = None
    operator: OperatorOut | None = None
