use bookdb;

# WHERE조건문 1)비교
-- 저자가 '홍길동'인 도서의 도서명, 저자 조회
select bookName, bookAuthor 
	from book 
    where bookAuthor = '홍길동';

-- 가격이 30000 이상인 도서의 도서명, 가격, 재고 조회
select bookName, bookPrice, bookStock 
	from book 
    where bookPrice >= 30000;


# WHERE조건문 2)논리
-- 재고량이 3~5인 도서 조회
select * from book 
	where bookStock between 3 and 5;
select * from book
	where bookStock >= 3 and bookStock <= 5;
    
-- 저자가 '홍길동'이면서 재고가 3권 이상인 도서 조회
select * from book where bookAuthor = '홍길동' and bookStock >= 3;

-- 저자가 '홍길동' 또는 '성춘향'인 도서 조회
select * from book where bookAuthor = '홍길동' or bookAuthor = '성춘향';


# WHERE조건문 3)범위: BETWEEN AND
-- 도서 가격이 25000~35000인 도서명, 도서가격 조회
select * from book where bookPrice between 25000 and 35000;


# WHERE조건문 4) 리스트에 포함: IN, NOT IN
-- 출판사가 '좋은출판사'와 '강남출판사'인 도서의 도서이름, 저자 조회
select bookName, bookAuthor from book 
	where pubNo in 
	(select pubNo from publisher 
    where pubName in ('좋은출판사', '강남출판사'));

-- '좋은출판사'가 아닌 출판사에서 출간한 도서의 도서명, 출판사번호 조회
select bookName, pubNo from book 
	where pubNo not in 
	(select pubNo from publisher 
	where pubName='좋은출판사');

-- 저자가 '홍길동' 또는 '성춘향'인 도서 조회
select * from book where bookAuthor in ('홍길동', '성춘향');


# WHERE조건문 5) NULL: IS NULL, IS NOT NULL
-- 고객의 취미가 빈문자열인 데이터 조회
select * from bookclient where clientHobby in ('', ' ');

-- 고객의 취미가 빈문자열인 경우 취미의 값을 NULL로 변경
update bookclient set clientHobby=null where clientHobby in ('', ' ');

-- 고객의 취미가 NULL인 데이터 조회 
select * from bookclient where clientHobby is null;


# WHERE조건문 6) 패턴매칭 LIKE (%, _)
-- 1990년대 출생한 고객의 이름과 생일 조회
select clientName, clientBirth from bookclient where clientBirth like '199%';

-- 이름이 네 글자인 고객 정보 조회
select * from bookclient where clientName like '____'; 

-- 고객이름에 '배'가 들어가는 고객의 정보 조회 
select * from bookclient where clientName like '%배%';

