# 실습문제: bookdb 작성
-- create database bookdb;

# publisher 테이블
create table publisher(
	pubNo varchar(10) not null,
    pubName varchar(20),
    constraint PK_publisher_pubNo primary key(pubNo)
);

insert into publisher values ('1', '서울 출판사'), ('2', '도서출판사 강남'), ('3', '정보출판사');


# book 테이블
select * from book;
desc book;

alter table book modify bookNo varchar(10) not null;
alter table book add constraint PK_book_bookNo primary key(bookNo);

alter table book modify bookName varchar(20);
alter table book modify bookAuthor varchar(30);
alter table book modify bookDate date;
alter table book modify pubNo varchar(10);

alter table book add constraint FK_book_publisher 
	foreign key(pubNo) references publisher(pubNo);
    

# bookClient 테이블
select * from bookClient;
desc bookClient;

alter table bookClient modify clientNo varchar(10) not null;
alter table bookClient modify clientBirth date;
alter table bookClient modify clientName varchar(30);
alter table bookClient modify clientPhone varchar(13);
alter table bookClient modify clientAddress varchar(50);
alter table bookClient modify clientHobby varchar(30);
alter table bookClient modify clientGender varchar(1);

alter table bookClient add constraint PK_bookClient_clientNo primary key(clientNo);


# bookSale 테이블
select * from bookSale;
desc bookSale;

alter table bookSale modify bsNo varchar(10) not null;
alter table bookSale modify bsDate date;
alter table bookSale modify clientNo varchar(10) not null;
alter table bookSale modify bookNo varchar(10) not null;

alter table bookSale add constraint PK_bookSale_bsNo primary key(bsNo);
alter table bookSale add constraint FK_bookSale_bookClient 
	foreign key(clientNo) references bookClient(clientNo);
alter table bookSale add constraint FK_bookSale_book 
	foreign key(bookNo) references book(bookNo);    