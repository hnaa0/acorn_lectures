/*
DML(2): Update
- 특정한 컬럼(열/필드)의 값을 수정 -> 데이터 수정
- 조건에 맞는 행을 찾아서 열의 값을 수정

- 형식:
	UPDATE 테이블명 SET 컬럼=값 WHERE 조건;

-예:
	update booksale set prdName='UHD TV' where prdNo='5'; 
*/

update marketdb.product set price=130 where product_id='3';
select * from marketdb.product;

# 문제. 
-- bookdb에서 도서번호가 '1001'인 도서의 가격을 25000으로 수정
select * from book;
update book set bookPrice=25000 where bookNo='1001';

-- 출판사 번호가 '1'인 출판사의 이름을 '좋은출판사'로 변경
select * from publisher;
update publisher set pubName='좋은출판사' where pubNo='1';