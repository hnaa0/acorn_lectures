/*
DML(4): SELECT문
- 테이블의 조회
	: 조건에 맞는 행에서 지정된 컬럼을 조회
	  (그룹별 연산, 정렬)

- 형식
SELECT [ALL DISTINCT] 열이름 리스트 
	FROM 테이블명
	[WHERE 검색조건(들)]
    [GROUP BY 열이름]
    [HAVING 검색조건(들)]
    [ORDER BY 열이름 [ASC|DESC]];
    
SELECT [ALL DISTINCT] 열이름 리스트 => 검색할 열 기술

FROM 테이블명 => 데이터를 검색할 테이블명 기술

WHERE 검색조건(들) => 질의 결과에 포함될 행들이 만족해야 할 조건들

GROUP BY 열이름]=> 그룹 질의 (특정 열로 그룹화한 후 각 그룹에 대해 한 행씩 질의 결과 생성)

HAVING 검색조건(들) => GROUP BY 절에 의해 구성된 그룹들에 대해 적용할 조건

ORDER BY 열이름 [ASC|DESC] => 특정 열의 값을 기준으로 질의 결과를 정렬
	ASC: 오름차순, DESC: 내림차순
    
[실행순서]
SELECT	DISTINCT	FROM	WHERE	GROUP BY	HAVING	ORDER BY
   5		6		  1		  2			3		  4			7
*/

# 예제. 데이터베이스 bookdb
# book, bookclient, booksale 테이블의 모든 행들을 제거 후 
# table data import widzard를 이용해 다시 데이터 추가
use bookdb;

# 데이터 삭제
delete from booksale;
delete from bookclient;
delete from book;

# 데이터 조회
select * from publisher;
select * from book;
select * from bookclient;
select * from booksale;

#데이터 임포트 후 데이터 조회로 확인 

/*
	select from ~ where절
    형식:
		select *
			from 테이블명 
			where 조건식;
            
		select [all|distinct] 컬럼명, 컬럼명, ... 
			from 테이블명 
			where 조건식;
*/

# select [ALL | DISTINCT]문
#	ALL -> 중복 출력(모든 레코드 출력), 기본값
#	DISTINCT -> 중복된 레코드(행)을 한 번만 출력
-- 책 가격이 3만원 이상인 도서 조회
select * from bookdb.book 
	where bookPrice >= 30000;

-- 책 가격이 3만원 이상인 도서의 도서명, 가격, 저자 조회
select bookName, bookPrice, bookAuthor 
	from bookdb.book 
	where bookPrice >= 30000;

-- 책 가격이 3만원 이상인 도서의 도서명, 가격, 저자 조회 => 중복데이터는 한 번만 출력
select distinct bookPrice, bookAuthor 
	from bookdb.book 
	where bookPrice >= 30000;
    
-- 도서의 저자들 조회
select bookAuthor from book;
select distinct bookAuthor from book;

/*
# where절: 조건에 따른 행 조회

where 조건식에 사용되는 연산자들
1) 비교: >, <, >=, <= =, !=
	price >= 10000
    
2) 논리: AND, OR
	price >= 10000 and price <= 30000

3) 범위: BETWEEN 시작 AND 끝
	price between 10000 and 30000

4) 리스트에 포함여부(멤버): IN, NOT IN
	price in [10000, 20000, 30000]
    pubName in ['좋은출판사', '서울출판', '종로출판사']

5) NULL: IS NULL, IS NOT NULL
	clientHobby is null

6) 패턴매칭: LIKE 문자열서식 (%, _)
	%: all
    _: 단일문자(문자하나)
		ex. bookName like '파이썬%'	=> '파이썬' 문자열로 시작하는 문자열
			bookName like '%파이썬'	=> '파이썬' 문자열로 끝나는 문자열
            bookName like '%파이썬%'	=> '파이썬' 문자열이 들어있는 모든 문자열
            bookName like '%'		=> 0개 이상의 문자를 가진 문자열
            bookName like '_' 		=> 단일문자
            bookName like '____' 	=> 4개의 문자로 구성된 문자열
*/