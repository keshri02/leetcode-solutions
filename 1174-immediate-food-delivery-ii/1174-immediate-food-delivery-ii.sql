# Write your MySQL query statement below
select 
round(sum(case when d.order_date = d.customer_pref_delivery_date then 1 else 0 end)*100/count(*),2) as immediate_percentage
from Delivery d
inner join (select customer_id,min(order_date) as first_order
from Delivery
group by customer_id) first_order
on d.customer_id = first_order.customer_id and d.order_date=first_order.first_order;