/*
그룹별 집계: GROUP BY

- 특정 열(컬럼)을 기준으로 그룹화한 후 각 그룹에 대한 질의 결과를 한 행씩 생성
- 형식:
	SELECT 집약키컬럼, 집계함수(컬럼), ...
		FROM 테이블명
        GROUP BY 열이름
        
	집약키: GROUP BY에서 지정된 열이름
		  집약키는 여러 개 지정 가능
	집약키에 따라 그룹화한 후 그룹별로 집계함수나 조건에 따른 질의 결과 생성
    HAVING 검색(필터링)조건은 반드시 GROUP BY 뒤에 와야 함. ORDER BY 뒤에 오면 오류
    
- 주의사항:
	SELECT구에서 1개의 값을 반환하는 상수, GROUP BY에서 사용한 열, 
    집계함수만 나올 수 있음
- 그룹별 연산 단계:
	1단계(SPLIT): 그룹별 데이터 분리
    2단계(APPLY): 집계함수나 그룹별 연산 적용
    3단계(MERGE): 그룹별 연산 결과 통합
*/

select * from booksale;

-- 도서별 주문량 합계
select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo;

-- 도서별 주문량 합계를 도서 번호의 순서별로 정렬하여 출력
select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo 
    order by bookNo;

desc booksale;
select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo 
    order by 1; -- 첫번째 컬럼 (bsNo) 기준으로 정렬

select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo 
    order by 1 desc;
    
select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo 
    order by 2; -- 두 번째 컬럼 (bsDate) 기준으로 정렬

-- 별칭이름 기준 정렬
# 별침이름을 GROUP BY에 사용할 때 '' 사용x
# 별칭이름에 공백이 들어간 경우 여러 개의 이름으로 구분되므로 반드시 별칭이름은 공백 없이 한 단어로 표기할 것
select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo 
    order by 주문량합계; -- 별칭이름을 기준으로 정렬
    
# GROUP BY + WITH ROLLUP
-- 그룹별 집계 뒤에 전체 요약(총계) 정보를 함께 제시
-- GROUP BY 뒤에 사용
select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo
    with rollup;

select bookNo, sum(bsQty) as '주문량합계' 
	from booksale 
    group by bookNo 
    with rollup
    order by 주문량합계;
    
# GROUP BY + HAVING절
-- HAVING 검색조건(필터링)
-- GROUP BY에 의해 구성된 그룹들에 대해 적용할 조건 기술
-- 검색조건(필터링): 집계함수, 비교연산을 주로 사용 
-- GROUP BY 없이 단독으로 사용 불가 
-- WHERE절 뒤에 위치 
-- WHERE절: 개별 행 필터링 / HAVING: 그룹별 필터링 

-- 출판사별 도서총수 출력
select pubNo, count(*) as '도서총수' 
	from book 
    group by pubNo;

-- 출판사별 가격이 25000원 이상의 도서수 출력
# 가격이 25000원 이상의 도서 -> 개별 행
select pubNo, count(*) as '도서총수' 
	from book 
    where bookPrice>=25000
    group by pubNo;
    
-- 출판사별 도서의 평균 가격이 25000원 이상인 출판사 출력 
select pubNo, count(*) as '도서총수' 
	from book
    group by pubNo
    having avg(bookPrice) >= 25000;
    
-- 출판사별 도서의 평균가격 조회
select pubNo, avg(bookPrice) as '평균가격' 
	from book
    group by pubNo;
    
-- 출판사별 도서의 가격이 25000원 이상인 도서수가 3초과인 경우 조회
select pubNo, count(*) as '도서총수' 
	from book
    where bookPrice >= 25000
    group by pubNo
    having count(*)>3;
    
## group by절에 대한 결과를 group_concat()을 사용해 리스트화
select count(*)
	from book
    where bookPrice >= 25000 and pubNo='1';
    
select count(*)
	from book
    where bookPrice >= 25000 and pubNo='2';
    
select count(*)
	from book
    where bookPrice >= 25000 and pubNo='3';
    
-- 고객별 구매한 책번호 조회
select bookNo
	from booksale
    where clientNo='1';
    
select bookNo
	from booksale
    where clientNo='2';
    
select bookNo
	from booksale
    where clientNo='3';
    
-- 그룹별 집계 결과를 병합하기 어려움 <- 그룹별 결과가 서로 다른 길이를 가짐
-- Error Code: 1054. Unknown column 'cientNo' in 'group statement'    
-- select bookNo
-- 		from booksale
--  	group by clientNo;

select clientNo, group_concat(bookNo) as 'bookID' 
	from booksale
	group by clientNo;

select clientNo, group_concat(bookNo separator ' ') as 'bookID' 
	from booksale
	group by clientNo;
    

# 연습문제
-- 1. 도서 테이블에서 가격 순으로 내림차순 정렬하여, 도서명, 저자, 가격 출력 (가격이 같으면 저자 순으로 오름차순 정렬)
select bookName, bookAuthor, bookPrice 
	from book 
    order by bookPrice desc, bookAuthor asc;

-- 2. 도서 테이블에서 저자에 '길동'이 들어가는 도서의 총 재고 수량 계산하여 출력
select count(*) as 총재고수량 
	from book 
    where bookAuthor like '%길동%';

-- 3. 도서 테이블에서 ‘좋은출판사' 도서 중 최고가와 최저가 출력 publisher
select max(bookPrice) as '최고가', min(bookPrice) as '최저가' 
	from book 
    where pubNo in 
    (select pubNo 
		from publisher 
        where pubName='좋은출판사');
        
select max(bookPrice) as '최고가', min(bookPrice) as '최저가' 
	from book 
    where pubNo = '1';
    
-- 4. 도서 테이블에서 출판사별로 총 재고수량과 평균 재고 수량 계산하여 출력
select pubNo, sum(bookStock)  as '총 재고수량', 
	round(avg(bookStock)) as '평균 재고수량' 
	from book
    group by pubNo;

-- 5. 도서판매 테이블에서 고객별로 ‘총주문수량’과 ‘총주문건수’ 출력.
select clientNo, 
	sum(bsQty) as '총주문수량', 
    count(*) as '총주문건수' 
	from booksale 
    group by clientNo;

-- 6. 도서판매 테이블에서 고객별로 ‘총주문수량’과 ‘총주문건수’ 출력, 단 주문 건수가 2이상인 고객만 해당
select clientNo, 
	sum(bsQty) as '총주문수량',	 
    count(*) as '총주문건수' 	
	from booksale 			# 1
    group by clientNo		# 2
    having 총주문건수 >= 2;		# 3
# having count(clientNo) >= 2 해도 지금은 결과가 같지만 
# count 안에 컬럼명을 넣을 시 null은 제외되므로 주의