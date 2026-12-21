/*
DML(3): DELETE문
- 테이블에 있는 기존 행을 삭제
- 형식
	DELETE FROM 테이블명 WHERE 조건;
-예.
	DELETE FROM product WHERE prdName='그늘막텐트'; # 조건에 맞는 행 삭제
    DELETE FROM product; # 테이블의 모든 행 삭제
*/

delete from marketdb.product where product_name='거품목욕제';

# 문제. bookdb에서
-- 도서명이 '자료구조'인 행을 삭제
delete from book where bookName='자료구조';
select * from book;

-- 도서 발행일이 2019년도인 행을 삭제
delete from book where bookDate like '2019%';
delete from book where '2019-01-01'<=bookDate and bookDate<='2019-12-31';
delete from book where bookDate between '2019-01-01' and '2019-12-31';

-- 취미가 빈문자열인 행 삭제
delete from bookclient where clientHobby='';