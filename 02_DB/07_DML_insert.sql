/* 
# DML: insert문
- 테이블에 레코드 삽입(추가)
insert into 테이블명 (컬럼명1, 컬럼명2, ...) values (값1, 값2, ...);
=> 컬럼 순서와 개수가 일치해야 함
*/
use marketdb;

# membertype 테이블 데이터 삽입
insert into membertype (membertype_id, membertype) values (1, '보통회원');
insert into membertype (membertype_id, membertype) values (2, '일반회원');
select * from membertype;

# customer 테이블 데이터 삽입
insert into customer (customer_id, customer_name, birthday, membertype_id) 
	values (1, '김바람', '1984-06-24', 2);
insert into customer (customer_id, customer_name, birthday, membertype_id) 
	values (2, '이구름', '1990-07-16', 1);
insert into customer (customer_id, customer_name, birthday, membertype_id) 
	values (3, '박하늘', '1976-03-09', 2,
			(4, '강산', '1991-05-04', 1),
			(5, '유바다', '1993-04-21', 2);

# product 테이블 데이터 삽입
-- 기본값이 있는 필드를 지정하지 않는 경우, 기본값이 지정
insert into product (product_id, product_name, stock, price) 
	values (1, '약용 입욕제', 100, 70),
			(2, '약용 핸드솝', 23, 700),
            (3, '천연 아로마 입욕제', 4, 120),
            (4, '거품 목욕제', 23, 120);

select * from product;


# 데이터 임포트를 이용한 테이블 생성/데이터 입력
/*
1단계: 스키마 탭에서 데이터베이스 이름 선택 후 마우스 우클릭 - [table data import widzard] 선택
2단계: 임포트할 데이터 파일(csv) 지정 - [next]
3단계: 기존의 테이블에 데이터 임포트할지 새로운 테이블을 만들지 선택
	- 기존의 테이블에 데이터 임포트인 경우: 테이블 지정 - [next]
    - 새로운 테이블에 데이터 임포트인 경우: 테이블명 지정 - [next]
4단계: 임포트할 데이터와 테이블의 컬럼이 일치하는지 확인 - [next]
	- 새 테이블 만들면 반드시 컬럼별 데이터 유형 지정
5단계: Repare import / import data file - [next] - 수행 
6단계: 데이터 생성 메시지 출력
*/
select * from productorder;

desc productorder;

# 문제. product.csv 파일을 임포트하여 새로운 product2 테이블 생성하고,
# product 테이블과 같은 형식의 데이터로 변경

#product.csv 파일을 임포트해서 새로운 테이블 product2 생성
select * from product2;
desc product2;

# 생성된 product2 테이블 구조 변경
alter table product2 drop prdMaker, drop prdColor, drop ctgNo;

alter table product2 change prdNo product_id int not null;
alter table product2 add constraint PK_product2_product_id primary key(product_id);
alter table product2 change prdName product_name varchar(20) not null;
alter table product2 change prdPrice price int default 0 check(price >= 0);
alter table product2 add stock int default 0 check(stock >= 0);
