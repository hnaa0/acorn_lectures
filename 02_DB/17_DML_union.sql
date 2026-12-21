/*
유니온(UNION)
- 여러 테이블을 위/아래로 합치기
- 합치는 테이블들의 컬럼이 모두 동일해야 함 
*/

create schema uniondb;

# 임포트 위자드로 테이블 생성
-- imquiry2018, imquiry2019, imquiry2020

select * from uniondb.inquiry2018;
desc uniondb.inquiry2018;

-- 2018 2019 union
select * from uniondb.inquiry2018
union
select * from uniondb.inquiry2019;

-- 2018 2020 union
select * from uniondb.inquiry2018
union
select * from uniondb.inquiry2020;

select * from uniondb.inquiry2018
union all
select * from uniondb.inquiry2020;

-- 2019과 2020를 union
select * from uniondb.inquiry2019
union
select * from uniondb.inquiry2020;

select * from uniondb.inquiry2018
union
(select * from uniondb.inquiry2019 limit 1);

select * from uniondb.inquiry2018
union
select * from uniondb.inquiry2019 limit 1;

(select * from uniondb.inquiry2018 limit 2)
union
(select * from uniondb.inquiry2019 limit 1);

(select * from uniondb.inquiry2018 limit 3)
union
(select * from uniondb.inquiry2020 limit 2) 
	order by star desc;