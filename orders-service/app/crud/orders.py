from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.orders import OrderCreate, OrderUpdate
from app.models.orders import Order
from app.models.order_items import OrderItem
from app.utils.responses import ResponseHandler
from sqlalchemy.orm import joinedload
#from app.core.security import get_current_user
import httpx

from shared.utils import fetch_product_info


class OrdersService:
    @staticmethod
    async def get_all_orders(db: AsyncSession):
        query = (
            select(Order)
            .order_by(Order.id.asc())
        )
        result = await db.execute(query)
        orders = result.unique().scalars().all()        
        message = f"Page with orders"
        return ResponseHandler.success(message, orders)

    @staticmethod
    async def get_order(db: AsyncSession, order_id: int):
        try:
            query = (
                select(Order)
                .filter(Order.id == order_id)
            )
            result = await db.execute(query)
            order = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)       
        return ResponseHandler.get_single_success("order", order_id, order)

    @staticmethod
    async def create_order(db: AsyncSession, order: OrderCreate):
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
            print("Order item with id: ", product_id, " price: ", price, " quantity: ", quantity)
            order_item = OrderItem(
                product_id=product_id, 
                quantity=quantity, 
                subtotal=subtotal
            )
            total_sum += subtotal

            order_items.append(order_item)
        order = Order(order_items=order_items, total_sum=total_sum, **order_dict)
        db.add(order)
        await db.commit()
        await db.refresh(order)
        return ResponseHandler.create_success("Order", order.id, order)

    @staticmethod
    async def update_order(db: AsyncSession, order_id: int, updated_order: OrderUpdate):
        try:
            query = (
                select(Order)
                .filter(Order.id == order_id)
            )
            result = await db.execute(query)
            order = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)       
        await db.delete(order)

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

        order.total_sum = sum(item.subtotal for item in order.order_items)

        await db.commit()
        await db.refresh(order)
        return ResponseHandler.update_success("Order", order.id, order)

    @staticmethod
    async def delete_order(db: AsyncSession, order_id: int):
        try:
            query = (
                select(Order)
                .options(joinedload(Order.order_items))
                .filter(Order.id == order_id)
            )
            result = await db.execute(query)
            order = result.scalars().first()
            print("Order to delete: ", order)
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)  
        for order_item in order.order_items:
            await db.delete(order_item)
        await db.delete(order)
        await db.commit()
        return ResponseHandler.delete_success("Order", order_id, order)    