# 테이블 구조 확인:
-- desc 테이블명;
-- describe 테이블명;
desc student;
describe lecture;

/*
 1. ALTER 문
 : 테이블 수정
	- 테이블에 대한 정의 변경
    - 새로운 열(컬럼/필드)을 추가
    - 특정 열의 기본값 변경 
    - 특정 열 삭제 등
    
 2. ALTER 문 형식
 ALTER TABLE
	ADD: 열 추가
    RENAME COLUMN: 열 이름 변경
    MODIFY: 열의 데이터 형식 변경
    CHANGE: 열 이름과 데이터 형식 변경
    DROP COLUMN: 열 삭제
    DROP: 여러 개 열 삭제
    DROP PRIMARY KEY: 기본키 삭제
    DROP CONSTRAINT: 제약조건 삭제
*/

# ALTER문 1. 열 추가 ADD
/*
ALTER TABLE 테이블명 ADD 컬럼이름 자료형;
ALTER TABLE 테이블명 ADD (컬럼이름1 자료형, 
						컬럼이름2 자료형,
                        ...,
                        컬럼이름N 자료형);
*/
use testdb2;
alter table student add stdAge varchar(2);

alter table student add (
	stdTel varchar(15),
    stdPostCode varchar(6)
);

alter table student add stdAddress2 varchar(50);

# ALTER문 2. 열 속성 변경 modify
-- ALTER TABLE 테이블명 MODIFY 컬럼이름 변경할데이터형식;
alter table student modify stdName varchar(20) null;

# ALTER문 3. 열 이름 변경 RENAME COLUMN
-- ALTER TABLE 테이블명 RENAME COLUMN 변경전이름 TO 변경후이름;
alter table student rename column stdTel to stdHp;

# ALTER문 4. 컬럼이름과 데이터유형을 함께 변경 CHANGE
-- ALTER TABLE 테이블명 CHANGE 컬럼변경전이름 변경후이름 데이터형식;
alter table student change stdAddress stdAddress1 varchar(30);

# ALTER문 5. 컬럼 삭제 DROP
-- ALTER TABLE 테이블명 DROP COLUMN 컬럼명; # 한 컬럼만 삭제
/* ALTER TABLE 테이블명 DROP 컬럼명1, 
					DROP 컬렴명2, ...; # 여러 컬럼 삭제
*/
alter table student drop column stdHp;
alter table student drop stdAge,
					drop stdAddress2,
					drop stdPostCode;

# ALTER문 6. 제약조건 변경(1) 기본키/외래키 삭제 DROP CONSTRAINT
/*
- 기본키 삭제:
	ALTER TABLE 테이블명 DROP PRIMARY KEY;
-제약조건 삭제:
	ALTER TABLE 테이블명 DROP CONSTRAINT 제약조건이름;
*/ 
# 기본키를 참조하고 있는 다른 테이블이 있는 경우 기본키 삭제 불가
# 외래키 먼저 삭제한 후 기본키 삭제 가능

# 외래키 제약조건 삭제
alter table student drop constraint FK_student_department;
alter table professor drop constraint FK_professor_department;

# 기본키 삭제
alter table department drop primary key;
# 원인: department 테이블의 기본키 컬럼을 참조하는 테이블이 존재하기 때문
-- Error Code: 1553. Cannot drop index 'PRIMARY': needed in a foreign key constraint	0.000 sec
# 해결방법: 기본키를 외래키로 갖는 테이블에서 외래키 제약 조건을 먼저 삭제해야 함

# ALTER문 6. 제약조건 변경(2) 기본키/외래키 제약조건 추가
# 기본키 제약조건 추가
-- ALTER TABLE 테이블명 ADD PRIMARY KEY (컬럼명);
-- ALTER TABLE 테이블명 ADD CONSTRAINT 제약조건이름 PRIMARY KEY(컬럼명);
# 외래키 제약조건 추가
-- ALTER TABLE 테이블명 ADD CONSTRAINT 제약조건이름 FOREIGN KEY(컬럼명) REFERENCES 참조테이블명(컬럼명);

# 외래키 설정하려면 먼저 기본키를 갖는 테이블에서 기본키를 설정해야 함
alter table department add constraint PK_department_dptNo primary key(dptNo);

alter table professor add constraint FK_professor_dptNo 
foreign key(dptNo) references department(dptNo);
alter table student add constraint FK_student_dptNo 
foreign key(dptNo) references department(dptNo);

desc professor;
desc student;

# 참고. 제약조건 목록 보기
show databases;
select * from information_schema.table_constraints where constraint_schema = 'testdb2';

# ALTER문 6. 제약조건 변경(3) : 외래키 제약조건 설정값 변경
/*
 ** 외래키 제약조건 시 On Update RESTRICT / On Update RESTRICT로 설정된 이유
	- 외래키로 참조되고 있는 기본키를 갖는 테이블에서 행을 삭제하거나 변경할 때 오류 발생
	
    ex-1. department 테이블의 한 레코드의 학과코드를 3에서 10으로 변경 시 오류 발생
	ex-2. department의 세번째 레코드 삭제 시 오류 발생

 ** 외래키 제약조건 설정값 변경 방법:
	1단계: 외래키 기존 제약 조건 삭제
    2단계: 외래키 제약 조건 다시 설정 => on Update CASCADE / on Delete CASCADE 로 설정
    
*/
# 1단계. 외래키 제약 조건 삭제
alter table professor drop constraint FK_professor_dptNo;
alter table student drop constraint FK_student_dptNo;

# 2단계. 외래키 제약 조건 다시 설정
use testdb2;
alter table professor add constraint FK_professor_dptNo
	foreign key(dptNo) references department(dptNo)
    on delete restrict on update cascade;
alter table student add constraint FK_student_dptNo 
	foreign key(dptNo) references department(dptNo)
	on delete restrict on update cascade;
    
# ALTER문 7. check/default 제약조건 추가/삭제
/*
 - 제약조건 삭제나 변경 전 확인
*/
select * from information_schema.table_constraints
	where constraint_schema='testdb2' and table_name ='student'
/*
	student 테이블에 학생 정보를 추가할 때 학생을 5로 주면 오류 -> check 제약조건 때문에.
	INSERT INTO `testdb2`.`student` (`stdNo`, `stdName`, `stdYear`, `dptNo`) 
	VALUES ('1111', '공룡', '5', '2')	
    
	3819: Check constraint 'student_chk_1' is violated.	
*/

# CHECK 제약조건 삭제
alter table student drop constraint student_chk_1;

# check 제약조건 변경: 1<= stdYear <=5
alter table student add check(stdYear>=1 and stdYear<=5);

# ALTER문 8. 테이블 이름 변경 RENAMEprofessor
-- ALTER TABLE OLD테이블명 RENAME NEW테이블명;
-- RENAME TABLE OLD테이블명 TO NEW테이블명;