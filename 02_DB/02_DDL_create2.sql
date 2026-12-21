/* 연습문제: 
학과/학생 테이블 생성 
*/

-- create database testdb2 default character set utf8mb4;
use testdb2;
/*
create table department(
	dptNo varchar(10) not null primary key,
    dptName varchar(20) not null,
    dptTel varchar(13)
);

create table student(
	stdNo varchar(10) not null primary key,
    stdName varchar(8) not null,
    stdYear int default 4 check(1 <= stdYear and 4 >= stdYear),
    stdAddress varchar(35),
    stdBirthDay Date,
    dptNo varchar(10) not null,
    constraint FK_student_department foreign key(dptNo) references department(dptNo)
);
*/

create table professor(
	profNo char(5) not null,
    profName varchar(8),
    profPos varchar(10),
    profHp varchar(13),
    dptNo varchar(10) not null,
    constraint PF_professor_profNo primary key (profNo),
    constraint FK_professor_department foreign key(dptNo) references department(dptNo)
);

create table lecture(
	lectureNo char(5) not null,
    lectureName varchar(10),
    lectureScore int,
    profNo char(5) not null,
    constraint PF_lecture_lectureNo primary key (lectureNo),
    constraint FK_lecture_professor foreign key(profNo) references professor(profNo)
);
use testdb2;
create table score(
/*
	** 복합키로 주키 설정 시
	   필드명 뒤에 primary key를 각각 사용할 경우 오류 발생
	Error Code: 1068. Multiple primary key definded
    
	stdNo varchar(10) not null primary key,
    lectureNo char(5) not null primary key,
*/
	score int,
    grade char(4),
    stdNo varchar(10) not null,
    lectureNo char(5) not null,
    constraint PK_score_score_stdNo_lectureNo primary key(stdNo, lectureNo),
    constraint FK_score_student foreign key(stdNo) references student(stdNo),
    constraint FK_score_lecture foreign key(lectureNo) references lecture(lectureNo)
);

/*
 속성 값 자동 증가: AUTO_INCREMENT
 AUTO_INCREMENT = 100 : 기본값을 100부터 증가
 SET @@AUTO_INCREMENT_INCREMENT = 3 : 3씩 증가
*/
# 게시판(board): 제목, 작성자, 내용 
create table board(
	boardId int auto_increment not null primary key,
    boardTitle varchar(50) not null,
    boardAuthor varchar(30),
    boardContent varchar(200) not null
); 

-- alter table board auto_increment = 100;
-- set @@auto_increment_increment = 3;

# 시작 수를 작은 수로 다시 돌아가는건 적용이 안됨 
alter table board auto_increment = 10;
set @@auto_increment_increment = 1;


create table board2(
	boardId int auto_increment not null primary key,
    boardTitle varchar(50) not null,
    boardAuthor varchar(30),
    boardContent varchar(200) not null
); 

alter table board2 auto_increment = 10;
set @@auto_increment_increment = 3;

/*
 기존의 지정된 boardId 값을 재설정하여 변경
*/
set @count = 0;
update board2 set boardId = @count:=@count + 1;
# 모든 레코드의 boardId 값이 1부터 1씩 증가하는 값으로 변경됨: 경고 무시