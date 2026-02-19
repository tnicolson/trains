"""Populate the database with some famous trains to get started."""

from sqlmodel import Session, select

from app.database import create_db, engine
from app.models import Manufacturer, Operator, Train


MANUFACTURERS = [
    {"name": "Hitachi", "country": "Japan", "founded_year": 1910},
    {"name": "Kawasaki Heavy Industries", "country": "Japan", "founded_year": 1896},
    {"name": "Alstom", "country": "France", "founded_year": 1928},
    {"name": "Siemens", "country": "Germany", "founded_year": 1847},
    {"name": "Bombardier", "country": "Canada", "founded_year": 1942},
    {"name": "CRRC", "country": "China", "founded_year": 2015},
    {"name": "Stadler Rail", "country": "Switzerland", "founded_year": 1942},
]

OPERATORS = [
    {"name": "JR Central", "country": "Japan"},
    {"name": "JR East", "country": "Japan"},
    {"name": "SNCF", "country": "France"},
    {"name": "Deutsche Bahn", "country": "Germany"},
    {"name": "Eurostar", "country": "United Kingdom"},
    {"name": "Amtrak", "country": "United States"},
    {"name": "China Railway", "country": "China"},
    {"name": "SBB", "country": "Switzerland"},
]

TRAINS = [
    {
        "name": "Shinkansen N700S",
        "description": "The latest generation of Japan's famous bullet train, running on the Tokaido Shinkansen line between Tokyo and Osaka.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/57/JRC_N700S_J12.jpg/1280px-JRC_N700S_J12.jpg",
        "year_introduced": 2020,
        "top_speed_kmh": 300,
        "number_built": 40,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Hitachi",
        "operator_name": "JR Central",
    },
    {
        "name": "TGV Duplex",
        "description": "France's double-decker high-speed train. It can carry nearly 510 passengers on two levels and races across the French countryside.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/SNCF_TGV_Duplex_in_Zurich.jpg/1280px-SNCF_TGV_Duplex_in_Zurich.jpg",
        "year_introduced": 1996,
        "top_speed_kmh": 320,
        "number_built": 160,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Alstom",
        "operator_name": "SNCF",
    },
    {
        "name": "ICE 3",
        "description": "Germany's sleek Intercity-Express, connecting major cities across Germany and neighbouring countries at very high speeds.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a9/ICE3_Oberhaider-Wald-Tunnel.jpg/1280px-ICE3_Oberhaider-Wald-Tunnel.jpg",
        "year_introduced": 2000,
        "top_speed_kmh": 330,
        "number_built": 67,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Siemens",
        "operator_name": "Deutsche Bahn",
    },
    {
        "name": "Eurostar e320",
        "description": "The train that zooms under the English Channel through the Channel Tunnel, connecting London to Paris and Brussels.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/Eurostar_e320_at_St_Pancras.jpg/1280px-Eurostar_e320_at_St_Pancras.jpg",
        "year_introduced": 2015,
        "top_speed_kmh": 320,
        "number_built": 17,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Siemens",
        "operator_name": "Eurostar",
    },
    {
        "name": "Shinkansen E5",
        "description": "A beautiful green and white bullet train with a 15-metre long nose! It runs on the Tohoku Shinkansen line in northern Japan.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/JR_East_Shinkansen_E5%28Hayabusa%29_%2B_E6%28Komachi%29_coupling_in_Tokyo_20130713.jpg/1280px-JR_East_Shinkansen_E5%28Hayabusa%29_%2B_E6%28Komachi%29_coupling_in_Tokyo_20130713.jpg",
        "year_introduced": 2011,
        "top_speed_kmh": 320,
        "number_built": 59,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Hitachi",
        "operator_name": "JR East",
    },
    {
        "name": "CR400AF Fuxing",
        "description": "China's fastest train in regular service! Known as 'Fuxing' (meaning rejuvenation), it speeds across China's massive high-speed network.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/CR400AF-2127%4020210927.jpg/1280px-CR400AF-2127%4020210927.jpg",
        "year_introduced": 2017,
        "top_speed_kmh": 350,
        "number_built": 120,
        "train_type": "High-speed EMU",
        "manufacturer_name": "CRRC",
        "operator_name": "China Railway",
    },
    {
        "name": "Acela Express",
        "description": "America's only high-speed train, running along the Northeast Corridor from Washington D.C. through New York to Boston.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c4/Acela_2035_leaves_Baltimore.jpg/1280px-Acela_2035_leaves_Baltimore.jpg",
        "year_introduced": 2000,
        "top_speed_kmh": 240,
        "number_built": 20,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Bombardier",
        "operator_name": "Amtrak",
    },
    {
        "name": "Giruno",
        "description": "A modern tilting train that travels through the longest rail tunnel in the world - the Gotthard Base Tunnel in Switzerland!",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/30/RABe_501_Giruno_Erstfeld.jpg/1280px-RABe_501_Giruno_Erstfeld.jpg",
        "year_introduced": 2019,
        "top_speed_kmh": 250,
        "number_built": 29,
        "train_type": "High-speed EMU",
        "manufacturer_name": "Stadler Rail",
        "operator_name": "SBB",
    },
]


def seed():
    create_db()

    with Session(engine) as session:
        existing = session.exec(select(Train)).first()
        if existing:
            print("Database already has data, skipping seed.")
            return

        mfr_map: dict[str, Manufacturer] = {}
        for m in MANUFACTURERS:
            obj = Manufacturer(**m)
            session.add(obj)
            mfr_map[m["name"]] = obj
        session.flush()
        print(f"Created {len(mfr_map)} manufacturers")

        op_map: dict[str, Operator] = {}
        for o in OPERATORS:
            obj = Operator(**o)
            session.add(obj)
            op_map[o["name"]] = obj
        session.flush()
        print(f"Created {len(op_map)} operators")

        for t in TRAINS:
            t = dict(t)
            mfr_name = t.pop("manufacturer_name")
            op_name = t.pop("operator_name")
            train = Train(
                **t,
                manufacturer_id=mfr_map[mfr_name].id,
                operator_id=op_map[op_name].id,
            )
            session.add(train)
        session.commit()
        print(f"Created {len(TRAINS)} trains")

    print("Done!")


if __name__ == "__main__":
    seed()
