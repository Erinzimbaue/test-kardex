from fastapi import FastAPI, Body
from typing import Any
import requests

app = FastAPI()

@app.post(
    "/send_order_to_kardex",
    summary="Send raw Kardex payload to Odoo",
)
async def send_order_to_kardex(
    odoo_url: str = Body(
        ...,
        example="https://xxx.dev.odoo.com/cds_connector/kardex_pps",
        description="Odoo Kardex connector URL",
    ),
    payload: Any = Body(
        ...,
        example=[
            {
                "Lot": "25RM001535",
                "quantity": 2.0,
                "lineNumber": 1,
                "materialName": "E002083-D",
                "orderName": "WH/PC/51924",
                "info1": "MO/SN/06372-031",
                "directionType": "PICK",
            }
        ],
    ),
):
    r = requests.post(
        odoo_url,
        json=payload,
        timeout=30,
    )

    return {
        "odoo_url": odoo_url,
        "status": r.status_code,
        "response": r.text,
    }