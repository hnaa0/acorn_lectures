/*
조인(join)
- 두 테이블에 대한 공통키(컬럼)를 기준으로 하나의 행(튜플)으로 합침
- 조인 종류
	- 내부조인(inner join)
    - 외부조인(outer join)
*/

-- bookdb 사용 

# 1. 내부조인(inner join)
/*
공통 컬럼(기본키=외래키)의 값이 동일한 튜플(레코드)만 반환 
[형식]
# 조인문 표기방식(1): WHERE 조건을 사용 
select 열리스트 from 테이블1, 테이블2 
	where 테이블1.키 = 테이블2.키;

# 조인문 표기방식(2): JOIN ~ ON을 사용     
select 열리스트 from 테이블1 (inner) join 테이블2
	on 조인조건(기본키=외래키);
*/

# 조인문 표기방식(1): where 조건을 사용 
-- 도서 주문한 고객 명단(이름)과 주문량 출력

select * from booksale;
# booksale 테이블에는 고객이름이 없으므로 고객정보를 갖고 있는 bookclient 테이블과의 조인이 필요

select booksale.clientNo, clientName, bsQty  
	from booksale, bookclient 
	where booksale.clientNo=bookclient.clientNo;
# select문에서 사용하는 컬럼명 앞에 해당하는 테이블명을 명시적으로 지정함으로써 
# 서버에 정확한 위치를 알려주어 성능 향상

select bookdb.booksale.clientNo, bookdb.bookclient.clientName, bookdb.booksale.bsQty  
	from bookdb.booksale, bookdb.bookclient 
	where bookdb.booksale.clientNo=bookdb.bookclient.clientNo;
    
-- 스키마명.테이블명.컬럼명 => 너무 긺
-- => from 문에서 스키마명.테이블명을 별칭으로 지정하여 사용
-- => 별칭을 selectㅘ where절에서 사용함
select BS.clientNo, BC.clientName, BS.bsQty  
	from bookdb.booksale BS, bookdb.bookclient BC 
	where BS.clientNo=BC.clientNo;


# 조인문 표기방식(2): JOIN ~ ON을 사용  (명시적)
/*
	FROM 테이블
    JOIN 테이블B 
    ON 테이블A.컬럼C = 테이블B.컬럼C; 
*/
select BC.clientNo, BC.clientName, BS.bsQty  
	from bookdb.bookclient BC 
    join bookdb.booksale BS
	on BC.clientNo=BS.clientNo;
    
# 조인문 표기방식(3): INNER JOIN ~ ON을 사용  (명시적)
/*
	FROM 테이블
    INNER JOIN 테이블B 
    ON 테이블A.컬럼C = 테이블B.컬럼C; 
*/
select BC.clientNo, BC.clientName, BS.bsQty  
	from bookdb.bookclient BC 
    inner join bookdb.booksale BS
	on BC.clientNo=BS.clientNo;
    
select *  
	from bookdb.bookclient BC 
    inner join bookdb.booksale BS
	on BC.clientNo=BS.clientNo;
-- -> 공통 컬럼이 두 번 출력됨. 필요한 컬럼만 지정하여 출력할 것

-- 도서 주문한 고객번호와 고객이름 조회
select BC.clientNo, BC.clientName
	from bookdb.bookclient BC 
    inner join bookdb.booksale BS
	on BC.clientNo=BS.clientNo;
-- => 고객번호와 이름이 중복되어 출력 

# 중복된 튜플은 하나만 출력: DISTINCT 
select distinct BC.clientNo, BC.clientName
	from bookdb.bookclient BC 
    inner join bookdb.booksale BS
	on BC.clientNo=BS.clientNo;
    
# 내부조인 결과 정렬
select distinct BC.clientNo, BC.clientName
	from bookdb.bookclient BC 
    inner join bookdb.booksale BS
	on BC.clientNo=BS.clientNo 
    order by BC.clientName;

# 세 테이블 조인    
-- 주문한 도서의 고객명과 도서명 출력 
select BC.clientName, B.bookName 
	from bookclient BC, booksale BS, book B
    where BC.clientNo = BS.clientNo and BS.bookNo = B.bookNo;
    
select BC.clientName, B.bookName 
	from booksale BS
    inner join bookclient BC on BS.clientNo = BC.clientNo
    inner join book B on BS.bookNo = B.bookNo;
    
-- 주문한 고객번호와 고객이름, 도서명과 도서 가격 조회 
select BC.clientNo, BC.clientName, B.bookName, B.bookPrice 
	from bookclient BC, booksale BS, book B
	where BC.clientNo = BS.clientNo and BS.bookNo = B.bookNo;
    
select BC.clientNo, BC.clientName, B.bookName, B.bookPrice
	from booksale BS
    inner join bookclient BC on BS.clientNo = BC.clientNo
    inner join book B on BS.bookNo = B.bookNo;
    
-- 주문한 고객정보(번호와 이름), 도서정보(도서명, 가격), 주문정보(주문번호, 주문일자, 주문량, 주문금액) 조회
select BC.clientNo, BC.clientName, B.bookName, B.bookPrice, 
		BS.bsNo, BS.bsDate, BS.bsQty, BS.bsQty * B.bookPrice as 주문금액
	from bookclient BC, booksale BS, book B
    where BC.clientNo = BS.clientNo and BS.bookNo = B.bookNo;

select BC.clientNo, BC.clientName, B.bookName, B.bookPrice, 
		BS.bsNo, BS.bsDate, BS.bsQty, BS.bsQty * B.bookPrice as 주문금액
	from booksale BS
    inner join bookclient BC on BS.clientNo = BC.clientNo
    inner join book B on BS.bookNo = B.bookNo;

-- 주문한 고객정보(번호와 이름), 도서정보(도서명, 가격), 주문정보(주문번호, 주문일자, 주문량, 주문금액)를 최근주문일자 기준으로 조회
select BC.clientNo, BC.clientName, B.bookName, B.bookPrice, 
		BS.bsNo, BS.bsDate, BS.bsQty, BS.bsQty * B.bookPrice as 주문금액
	from bookclient BC, booksale BS, book B
    where BC.clientNo = BS.clientNo and BS.bookNo = B.bookNo
    order by BS.bsDate desc;

select BC.clientNo, BC.clientName, B.bookName, B.bookPrice, 
		BS.bsNo, BS.bsDate, BS.bsQty, BS.bsQty * B.bookPrice as 주문금액
	from booksale BS
    inner join bookclient BC on BS.clientNo = BC.clientNo
    inner join book B on BS.bookNo = B.bookNo
    order by BS.bsDate desc;

-- 2019년 이후 주문한 도서에 대한 주문일자, 고객명, 도서명, 도서가격, 주문수량, 주문금액 조회
select BS.bsDate, BC.clientName, B.bookName, B.bookPrice, 
		BS.bsQty, BS.bsQty * B.bookPrice as 주문금액
	from bookclient BC, booksale BS, book B
    where BC.clientNo = BS.clientNo and BS.bookNo = B.bookNo
    having BS.bsDate >= '2019-01-01';
    
select BS.bsDate, BC.clientName, B.bookName, B.bookPrice, 
		BS.bsQty, BS.bsQty * B.bookPrice as 주문금액
	from booksale BS
    inner join bookclient BC on BS.clientNo = BC.clientNo
    inner join book B on BS.bookNo = B.bookNo
    where BS.bsDate >= '2019-01-01';
    

-- -------------------------------------------------------
    
# 2. 외부조인(outer join)
/*
두 테이블의 공통컬럼으로 결합하되, 공통컬럼의 값이 없는 튜플도 반환 
- 좌측외부조인(left outer join): 왼쪽 테이블의 모든 정보 유지 
	SELECT 열리스트 
		FROM 테이블1 
        LEFT [OUTER] JOIN 테이블2 
        ON 조인조건(기본키=외래키);

- 우측외부조인(right outer join): 오른쪽 테이블의 모든 정보 유지 
	SELECT 열리스트 
		FROM 테이블1 
        RIGHT [OUTER] JOIN 테이블2 
        ON 조인조건(기본키=외래키);

- 완전외부조인(full outer join): 양쪽 테이블의 모든 정보 유지 
	좌측외부조인과 우측외부조인 결과 결합(UNION)하여 구현
	
*/

# 좌측외부조인 
select * 
	from bookclient BC
    left outer join booksale BS 
    on BC.clientNo = BS.clientNo
    order by BC.clientNo;
    
-- 고객 중 한 번도 구매한 적이 없는 고객(고객번호, 이름) 조회
select BC.clientNo, BC.clientName
	from bookclient BC
    left outer join booksale BS 
    on BC.clientNo = BS.clientNo
    where BS.clientNo is null
    order by BS.clientNo;

-- 도서 중 한 번도 판매된 적이 없는 도서 정보 조회 
select B.bookNo, B.bookName
	from book B
    left outer join booksale BS 
    on B.bookNo = BS.bookNo
    where BS.bookNo is null
    order by BS.bookNo;

# 우측외부조인
select * 
	from bookclient BC
    right outer join booksale BS 
    on BC.clientNo = BS.clientNo
    order by BC.clientNo;
    
-- 한 번이라도 주문한 적이 있는 고객의 번호와 이름 조회, 중복된 경우 한 번만 출력
select distinct BC.clientNo, BC.clientName
	from bookclient BC
    right outer join booksale BS 
    on BC.clientNo = BS.clientNo
    order by BC.clientNo;
    
# 완전외부조인(full outer join)
-- mySQL에서는 완전외부조인에 대한 명령어가 따로 없고, 죄측외부조인과 우측외부조인 결과를 union하여 결합 
select * 
	from bookclient BC
    left outer join booksale BS 
    on BC.clientNo = BS.clientNo
union
select * 
	from bookclient BC
    right outer join booksale BS 
    on BC.clientNo = BS.clientNo;