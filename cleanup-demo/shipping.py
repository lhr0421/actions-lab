import os
import sys
from typing import  Optional
import math

FREE_SHIPPING_THRESHOLD=50000
BASE_FEE = 3000
REMOTE_AREA_FEE    = 3000


def calculate_shipping( order_total:int, remote_area:bool=False )->int:
    """주문 금액과 도서산간 여부로 배송비를 계산한다."""
    if order_total >= FREE_SHIPPING_THRESHOLD :
        fee=0
    else:
        fee = BASE_FEE

    if remote_area :
        fee  +=  REMOTE_AREA_FEE
    return fee
# <=^오^=>
