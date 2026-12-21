/*
데이터 집계:
- 최대, 최소, 합계, 평균, ... 

집계함수:
- SUM(): 합계
- AVG(): 평균
- COUNT(): 선택된 열의 행 수(NULL값은 제외)
- COUNT(*): 전체 행의 수
- MAX(): 최대값
- MIN(): 최소값 

집계함수를 적는 곳은 정해져 있음 
-> SELECT 구
-> HAVING 구
-> ORDER BY 구

집계함수는 1개의 값을 반환하는 것만 함께 적을 수 있음 
- 상수, 집계함수, DISTINCT, 연산자 등
*/

# SUM(): 합계
-- 도서 테이블에서 총 재고 수량 계산해서 출력
-- 열이름 없이 총합만 출력
select sum(bookStock) from book;
# -> 집계 결과 테이블의 컬럼명은 sum(컬럼명)으로 저장됨

-- 집계 결과 컬럼명 지정
select sum(bookStock) as 'sum_of_bookSock' from book;

-- 집계 결과 열이름은 한글도 가능 
select sum(bookStock) as '총재고량' from book;

-- 고객번호 2인 고객이 주문한 도서의 총주문량 조회
select sum(bsQty) as '총주문량' from booksale where clientNo='2';

-- 최소주문량 조회
select min(bsQty) as '최소주문량' from booksale;
select * from booksale where bsQty=1;

-- 최대주문량 조회
select max(bsQty) as '최대주문량' from booksale;
select * from booksale where bsQty=9;

# 평균 AVG()
-- 평균주문량 
select avg(bsQty) as '평균주문량' from booksale;

-- 최소, 최대, 평균을 함께 출력
select min(bsQty) as '최소주문량', 
		max(bsQty) as '최대주문량', 
		avg(bsQty) as '평균주문량' 
		from booksale;
        
-- ROUND(): 수치값 반올림
select min(bsQty) as '최소주문량', 
		max(bsQty) as '최대주문량', 
		round(avg(bsQty)) as '평균주문량' 
		from booksale;

-- 총수: COUNT(), COUNT(컬럼명), COUNT(DISTINCT 컬럼명)
select count(*) from booksale;
select count(*) from bookclient;
select count(clientHobby) from bookclient;   
select count(bookNo) from booksale;  
select count(distinct bookNo) from booksale;        
     
     
# 문제
-- 1. 고객 테이블에서 남성 고객의 총 수 출력
select count(*) as '남성 고객 수' from bookclient where clientGender='남';

-- 2. 고객 테이블에서 취미에 null 들어 있는 행의 총수 출력
select count(*) as 'null 고객 수' from bookclient where clientHobby is null;
    
-- 3. 도서 테이블에서 총도서 수 출력
select count(*) as '총도서 수' from book;

-- 4. 도서 테이블에서 가장 싼 도서가격, 가장비싼 도서가격, 평균가격 출력
select min(bookPrice) as '가장 싼 도서가격', 
	max(bookPrice) as '가장비싼 도서 가격', 
    round(avg(bookPrice)) as '평균 가격' from book;