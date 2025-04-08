from sqlalchemy.orm import Session
from app.schemas.orders import OrderCreate, OrderUpdate
from app.models.models import Order, OrderItem
from app.utils.responses import ResponseHandler
from sqlalchemy.orm import joinedload
#from app.core.security import get_current_user
import httpx

from shared.utils import fetch_product_info

class OrdersService:
    @staticmethod
    async def get_all_orders(db: Session):
        orders = db.query(Order).order_by(Order.id.asc()).all()
        message = f"Page with orders"
        return ResponseHandler.success(message, orders)

    @staticmethod
    async def get_order(db: Session, order_id: int):
        try:
            order = db.query(Order).filter(Order.id == order_id).first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)       
        return ResponseHandler.get_single_success("order", order_id, order)

    @staticmethod
    async def create_order(db: Session, order: OrderCreate):
        order_dict = order.model_dump()
        order_items_data = order_dict.pop("order_items", [])
        order_items = []
        total_sum = 0
        for item_data in order_items_data:
            print("Item data: ", item_data)
            product_id = item_data['product_id']
            quantity = item_data['quantity']
            product_id = item_data['product_id']
            try:
                product = await fetch_product_info(product_id)
            except httpx.HTTPStatusError:
                ResponseHandler.not_found_error("Product", product_id)             
            price = product["data"]["price"]
            subtotal = quantity * price
            order_item = OrderItem(
                product_id=product_id, 
                quantity=quantity, 
                subtotal=subtotal
            )
            total_sum += subtotal

            order_items.append(order_item)
        db_order = Order(order_items=order_items, total_sum=total_sum, **order_dict)
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return ResponseHandler.create_success("Order", db_order.id, db_order)

    @staticmethod
    async def update_order(db: Session, order_id: int, updated_order: OrderUpdate):
        try:
            db_order = db.query(Order).filter(Order.id == order_id).first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)        
        db.query(OrderItem).filter(OrderItem.order_id == order_id).delete()

        for item in updated_order.order_items:
            product_id = item.product_id
            quantity = item.quantity 
            product_id = item.product_id
            try:
                product = await fetch_product_info(product_id)
            except httpx.HTTPStatusError:
                ResponseHandler.not_found_error("Product", product_id)  
            print("Product: ", product)
            price = product["data"]["price"]
            subtotal = quantity * price
            order_item = OrderItem(
                order_id=order_id,
                product_id=product_id,
                quantity=quantity,
                subtotal=subtotal
            )
            db.add(order_item)

        db_order.total_sum = sum(item.subtotal for item in db_order.order_items)

        db.commit()
        db.refresh(db_order)
        return ResponseHandler.update_success("Order", db_order.id, db_order)

    @staticmethod
    async def delete_order(db: Session, order_id: int):
        try:
            db_order = (
                db.query(Order)
                .options(joinedload(Order.cart_items).joinedload(OrderItem.product))
                .filter(Order.id == order_id, Order.user_id == order_id)
                .first()
            )
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)  
        for order_item in db_order.order_items:
            db.delete(order_item)
        db.delete(db_order)
        db.commit()
        return ResponseHandler.delete_success("Order", order_id, db_order)    