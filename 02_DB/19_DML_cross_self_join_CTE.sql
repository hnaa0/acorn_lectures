# 크로스(cross) 조인과 셀프(self) 조인
/*
1. 크로스 조인(cross join)
	- 두 테이블의 모든 경우의 수를 조합한 데이터가 필요할 때
    - 형식:
		SELECT 컬럼명
			FROM 테이블 1 
            CROSS JOIN 테이블2 
            WHERE 검색조건;
*/

create schema exdb;
use exdb;

create table department(
	dptNo varchar(5),
    dptName varchar(10)
);

create table location(
	locNo varchar(5),
    locName varchar(10)
);

# 데이터 삽입
insert into department (dptNo, dptName) 
	values ('1', '영업'), ('2', '마케팅'), ('3', '인사');
    
insert into location (locNo, locName) 
	values ('01', '서울'), ('02', '부산'), ('02', '인천'), ('04', '대전');
    
select *
	from location
    cross join department;
    
    
/*
2. 셀프 조인    
	- 자신과의 내부조인 
    - 동일한 테이블 사용 
    - 반드시 별칭을 사용해야 함 
    - 형식:
		select ...
			from 테이블 [as] A 
            [inner] join 테이블 [as] B
            on A.컬럼 = B.컬럼
    - 사용 목적: 
		1) 계층구조(트리구조) 표현 
			- 조직도(상사-부하관계)
            - 카테고리(대분류-중분류-소분류) 
            - 부품구조
        2) 같은 테이블 내의 데이터 비교 
			- 같은 부서 내 다른 직원 정보 비교 
            - 같은 제품군 에서 가격 비교 
*/ 
    
select A.dptName, B.dptName
	from department as A
    inner join department as B
    on A.dptNo = B.dptNo;
    
-- 예제 데이터
create table employee(
	empNo int primary key,
    empName varchar(20) not null,
    job varchar(30),
    managerNo int,
    salary int
);

insert into employee values
	(1001, '김대표', '대표이사', null, 10000000),
    (1002, '이부장', '개발부장', 1001, 7000000),
    (1003, '박부장', '영업부장', 1001, 6800000),
    (1004, '최과장', '개발과장', 1002, 5000000),
    (1005, '정대리', '개발대리', 1004, 4000000),
    (1006, '강사원', '개발사원', 1004, 3200000),
    (1007, '윤과장', '영업과장', 1003, 4800000),
    (1008, '한사원', '영업사원', 1007, 3000000);

/* 관계도

김대표(1001)
   │
   ├──────────────┐
   ↓              ↓
이부장(1002)    박부장(1003)
   │              │
   ↓              ↓
최과장(1004)    윤과장(1007)
   │              │
 ┌─┴───┐          ↓
 ↓     ↓      한사원(1008)
정대리   강사원
(1005) (1006)
*/

-- 직원 이름과 관리자 이름 조회하기
-- employee 테이블에는 관리자 이름이 저장되어 있지 않음
-- => 자기 자신과의 조인 필요
select *
	from employee E
    inner join employee M
    on E.managerNo = M.empNo;

select E.empName as 직원, M.empName as 관리자
	from employee E
    inner join employee M
    on E.managerNo = M.empNo;
    
-- 대표이사까지 출력: LEFT JOIN
select E.empName as 직원, M.empName as 관리자
	from employee E
    left join employee M
    on E.managerNo = M.empNo;
    
-- NULL 대신 '관리자없음' 출력
select E.empName as 직원, 
	ifnull(M.empName, '관리자없음') as 관리자
	from employee E
    left join employee M
    on E.managerNo = M.empNo;
    
-- where절 사용한 셀프조인
select E.empName as 직원, 
	ifnull(M.empName, '관리자없음') as 관리자
	from employee E, employee M
    where E.managerNo = M.empNo;
   
# 공통테이블 표현식 (Common Table Expression: CTE)
-- mySQL 8.0 이후 제공
/*
실제 데이터베이스에 생성되는 테이블은 아니지만 쿼리 실행 결과를 테이블처럼 활용하기 위한 논리적 테이블을 만들 때 사용 

[형식]
WITH [테이블명] (열이름1, 열이름2, ...)
	AS 
	(
		<SELECT문>
	)

SELECT [열이름] FROM [테이블명];


[목적]
1. 복잡한 sql 단순화: 긴 sql을 여러 단계로 분리 
2. 가독성 향상: 중첩된 서브쿼리를 이해하기 쉽게 표현 
3. 결과 재사용: 하나의 sql에서 CTE 결과를 여러 번 참조 
4. 단계적 데이터 처리: 조회 -> 집계 -> 필터링 등을 단계별 처리 
5. 재귀 처리: 조직도, 카테고리, 계층 구조 처리
6. 유지보수 향상: sql의 각 처리 단계가 명확해짐 
*/

with loc_dpt (locNo, locName, dptNo, dptName)
	as
    (
		select locNo, locName, dptNo, dptName
			from location
			cross join department
    )
select * from loc_dpt;
-- select locName, dptName from loc_dpt;

# bookdb에서 CTE 예
-- 출판사별 평균도서 가격이 25000원 이상인 출판사 조회 
select P.pubNo, P.pubName, avg(B.bookPrice) as avgPrice 
	from bookdb.publisher P, bookdb.book B
    where P.pubNo=B.pubNo
	group by P.pubNo
    having avgPrice >= 25000;

select P.pubNo, P.pubName, avg(B.bookPrice) as avgPrice 
	from bookdb.book B
    join bookdb.publisher P
    on B.pubNo = P.pubNo
    group by P.pubNo
    having avgPrice >= 25000;
    
with pubAvg as (
	select P.pubNo, P.pubName, avg(B.bookPrice) as avgPrice 
	from bookdb.book B
    join bookdb.publisher P
    on B.pubNo = P.pubNo
    group by P.pubNo
)    
select * from pubAvg
    where avgPrice >= 25000;
    
-- CTE 처리 흐름 단계
/*
	1단계. book 테이블과 publisher 테이블을 조인
    2단계. 출판사번호별로 group by 
    3단계. 평균가격 계산 
    4단계. pubAvg 공통 테이블 표현 
    5단계. pubAvg 공통 테이블에서 평균가격 >= 25000
    6단계. 최종 결과 

=> 서브쿼리나 복잡한 질의문에 대하여 CTE로 표현할 경우 단순화, 가독성 향상 
*/

-- 고객별 구매금액이 10만원 이상인 고객(번호, 이름, 총구매금액) 추출
/*

*/ 
select BC.clientNo, BC.clientName, sum(BS.bsQty * B.bookPrice) as 총구매금액
	from bookdb.booksale BS 
    inner join bookdb.bookclient BC on BS.clientNo = BC.clientNo
    inner join bookdb.book B on BS.bookNo = B.bookNo
    group by BC.clientNo
    having 총구매금액 >= 100000;
    
-- CTE 표현
with 
clientTotal as (
	select BC.clientNo, BC.clientName, sum(BS.bsQty * B.bookPrice) as totalPrice
		from bookdb.booksale BS 
		inner join bookdb.bookclient BC on BS.clientNo = BC.clientNo
		inner join bookdb.book B on BS.bookNo = B.bookNo
		group by BC.clientNo
),
highClient as (
	select *
     from clientTotal
     where totalPrice >= 100000
)
select * from highClient 
	order by totalPrice desc;
    
# 재귀 CTE
/*
-- 계층구조가 있는 데이터에서 많이 사용됨 
[형식]
with recursive CTE이름 as (
	-- Anchor query
    select ...
    
    union all
    
    -- Recursive query
    select ...
		from 테이블
        join CTE이름
        on ...
)
select 컬럼 from CTE이름;

-- 재귀 CTE에는 Anchor Query와 Recursive Query 두 부분이 있음 
첫 번째 Anchor Query: 재귀 탐색을 시작할 데이터
두 번째 Recursive Query: 이전 결과를 이용해 다음 데이터를 계속 탐색 
더 이상 데이터가 없으면 종료 
*/


# employee 테이블을 사용한 재귀CTE 예.
-- 대표부터 모든 하위 직원 조회하기 
with recursive empTree as (
	-- 시작점: 최상위 직원
	select empNo, empName, job, managerNo, 1 as level 
		from employee 
        where managerNo is null
        
	union all
    
    -- 하위 직원 반복 검색
    select E.empNo, E.empName, E.job, E.managerNo, T.level + 1
		from employee E
        inner join empTree T
        on E.managerNo = T.empNo
)
select * from empTree;

/* 재귀가 수행되는 과정
1단계: Anchor query -> 김대표: level=1
2단계: 김대표의 사원번호 1001을 managerNo로 가지고 있는 직원 탐색 -> 이부장: level=2, 박부장: level=2
3단계: 이부장, 박부장의 부하직원 탐색
		이부장 -> 최과장: level=3
        박부장 -> 윤과장: level=3
4단계: 최과장, 윤과장의 부하직원 탐색
		최과장 -> 정대리, 강사원: level=4
        윤과장 -> 한사원: level=4
5단계: 더 이상 하위 직원이 없으므로 재귀 종료
*/

-- 각 직원이 어떤 관리자를 거쳐 연결되는지 출력 
with recursive empTree as (
	-- 시작점: 최상위 직원
	select empNo, empName, job, managerNo, 1 as level, cast(empName as char(200)) as path
		from employee 
        where managerNo is null
        
	union all
    
    -- 하위 직원 반복 검색
    select E.empNo, E.empName, E.job, E.managerNo, T.level + 1, concat(T.path, '>', E.empName)
		from employee E
        inner join empTree T
        on E.managerNo = T.empNo
)
select * from empTree;

-- 특정 관리자의 모든 부하직원 조회하기 
-- 예. 이부장 아래에 있는 모든 직원 조회 
with recursive subEmpTree as (
	-- 시작점
	select empNo, empName, job, managerNo, 0 as level
		from employee 
        where empName = '이부장'
        
	union all
    
    -- 하위 직원 반복 검색
    select E.empNo, E.empName, E.job, E.managerNo, S.level + 1
		from employee E
        inner join subEmpTree S
        on E.managerNo = S.empNo
)
select * from subEmpTree;