-- create database marketdb;

# membertype table
create table membertype(
	membertype_id int not null,
    membertype varchar(5) not null,
    constraint PK_membertype_membertype_id primary key (membertype_id)
);

# customer table
create table customer (
    customer_id int not null,
    customer_name varchar(45),
    birthday date,
    membertype_id int not null,
    constraint PK_customer_customer_id primary key (customer_id),
    constraint FK_customer_membertype foreign key (membertype_id)
        references membertype (membertype_id)
);

create table product(
	product_id int not null,
    product_name varchar(20) not null,
    stock int default 0 check(stock >= 0),
    price int default 0 check(price >= 0),
    constraint PK_product_product_id primary key(product_id)
    );

create table productorder(
	order_id int auto_increment not null,
    customer_id int not null,
    product_id int not null,
    quantity int not null,
    price int not null,
    order_time datetime,
    constraint PK_productorder_order_id primary key(order_id),
	constraint FK_productorder_customer foreign key(customer_id) 
    references customer(customer_id),
    constraint FK_productorder_product foreign key(product_id) 
    references product(product_id)
);