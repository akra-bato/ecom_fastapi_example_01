from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.schemas.orders import OrderCreate, OrderUpdate
from app.models.orders import Order
from app.models.order_items import OrderItem
from app.utils.responses import ResponseHandler
import httpx

from shared.security import get_current_user
from shared.utils import fetch_product_info, fetch_user_info


class OrdersService:
    # Get All Orders    
    @staticmethod
    async def get_all_orders(
        token: str, 
        db: AsyncSession, 
        page: int, limit: int
    ):
        user_id = get_current_user(token)
        query = (
            select(Order)
            .filter(Order.user_id == user_id)
            .order_by(Order.id.asc())
            .offset((page - 1) * limit)
            .limit(limit)
        )
        result = await db.execute(query)
        orders = result.unique().scalars().all()        
        message = f"Page {page} with {limit} orders"
        return ResponseHandler.success(message, orders)

    # Get Order by ID
    @staticmethod
    async def get_order(
        token: str, 
        db: AsyncSession, 
        order_id: int
    ):
        user_id = get_current_user(token)
        try:
            query = (
                select(Order)
                .filter(Order.id == order_id, Order.user_id == user_id)
            )
            result = await db.execute(query)
            order = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)       
        return ResponseHandler.get_single_success("order", order_id, order)

    # Create a new Order
    @staticmethod
    async def create_order(
        token: str, 
        db: AsyncSession, 
        order: OrderCreate
    ):
        user_id = get_current_user(token)
        order_dict = order.model_dump()
        order_items_data = order_dict.pop("order_items", [])
        order_items = []
        total_sum = 0
        for item_data in order_items_data:
            product_id = item_data['product_id']
            quantity = item_data['quantity']
            try:
                product = await fetch_product_info(product_id)
            except httpx.HTTPStatusError:
                ResponseHandler.not_found_error("Product", product_id)             
            price_at_time = product["data"]["price"]
            subtotal = quantity * price_at_time
            print("Order item with id: ", product_id, " price: ", price_at_time, " quantity: ", quantity)
            order_item = OrderItem(
                product_id=product_id,
                price_at_time=price_at_time, 
                quantity=quantity, 
                subtotal=subtotal
            )
            total_sum += subtotal

            order_items.append(order_item)
       
        order = Order(
            order_items=order_items, 
            user_id=user_id,
            status="CREATED",
            total_sum=total_sum, 
            **order_dict)
        db.add(order)
        await db.commit()
        await db.refresh(order)
        return ResponseHandler.create_success("Order", order.id, order)

    # Update Order & OrderItem
    @staticmethod
    async def update_order(
        token: str, 
        db: AsyncSession, 
        order_id: int, 
        updated_order: OrderUpdate
    ):
        user_id = get_current_user(token)
        try:
            query = (
                select(Order)
                .filter(Order.id == order_id, Order.user_id == user_id)
            )
            result = await db.execute(query)
            order = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)    
        result = await db.execute(select(OrderItem).where(OrderItem.order_id == order_id))
        row = result.unique().scalar_one()            
        await db.delete(row)

        for item in updated_order.order_items:
            product_id = item.product_id
            quantity = item.quantity 
            # price_at_time = item.price_at_time
            try:
                product = await fetch_product_info(product_id)
            except httpx.HTTPStatusError:
                ResponseHandler.not_found_error("Product", product_id)  
            price_at_time = product["data"]["price"]
            subtotal = quantity * price_at_time
            order_item = OrderItem(
                order_id=order_id,
                product_id=product_id,
                price_at_time=price_at_time,
                quantity=quantity,
                subtotal=subtotal
            )
            db.add(order_item)

        order.total_sum = sum(item.subtotal for item in order.order_items)

        await db.commit()
        await db.refresh(order)
        return ResponseHandler.update_success("Order", order.id, order)

    # Delete Order and OrderItems
    @staticmethod
    async def delete_order(
        token: str, 
        db: AsyncSession, 
        order_id: int
    ):
        user_id = get_current_user(token)
        try:
            query = (
                select(Order)
                .options(joinedload(Order.order_items))
                .filter(Order.id == order_id, Order.user_id == user_id)
            )
            result = await db.execute(query)
            order = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("Order", order_id)  
        for order_item in order.order_items:
            await db.delete(order_item)
        await db.delete(order)
        await db.commit()
        return ResponseHandler.delete_success("Order", order_id, order)    