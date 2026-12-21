/*
정렬: ORDER BY [ASC | DESC]

- 특정한 열의 값을 기준으로 질의 결과 정렬
- 가장 마지막에 수행
- 형식
	SELECT FROM WHERE GROUP BY HAVING ORDER BY
    
    ORDER BY 컬럼명 [ASC | DESC]
    ASC: 오름차순, 기본값으로 생략 가능
    DESC: 내림차순
*/

-- 도서이름 순으로 도서 조회(도서이름 오름차순)
select * from book order by bookName;
# 정렬기준: 숫자(0-9) -> 알파벳(a-z) -> 한글(ㄱ-ㅎ)

-- 도서이름 순으로 도서 조회(도서이름 내림차순)
select * from book order by bookName desc;

-- 최근 발행일 순서로 도서 조회
select * from book order by bookDate desc;

# 출력 개수 제한: LIMIT
-- limit: 출력 레코드수 지정
select * from book order by bookDate desc limit 5;

-- limit offset 설정: 시작 위치 변경
select * from book order by bookDate desc limit 5 offset 3;

-- limit 시작, 개수
select * from book order by bookDate desc limit 1, 4;
select * from book limit 1, 4;

# 정렬의 조건을 두 개 이상 지정
-- 재고수량을 기준으로 내림차순 정렬, 재고수량이 동일한 경우 최근 발행일 순으로 정렬
select * from book order by bookStock desc, bookDate desc;