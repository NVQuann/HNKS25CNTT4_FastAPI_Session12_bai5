from fastapi import HTTPException
from sqlalchemy.orm import Session

from model import DiscountModel


def delete_discount(discount_id: int, db: Session):

    discount = db.query(DiscountModel).filter(DiscountModel.id == discount_id).first()

    if discount is None:
        raise HTTPException(
            status_code=404,
            detail="Discount not found"
        )

    db.delete(discount)
    db.commit()

    return {
        "message": "Delete discount successfully"
    }