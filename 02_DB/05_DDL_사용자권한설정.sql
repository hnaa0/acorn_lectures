# 사용자 계정 등록
-- create user '사용자아이디'@'호스트' indentified by '비밀번호'
# '호스트'
#	'%': 모든 ip에서 접속 허용
#	'localhost': 내부망에서만 허용(보안)

create user 'dbuser01'@'%' identified by 'pw12341234';
create user 'dbuser02'@'%' identified by 'pw12341234';

# 권한 부여
-- grant 권한목록 on 데이터베이스 to 사용자계정;
# 권한 목록:
#	select, insert, delete, update
#	create, alter, drop
#	all privileges

grant all privileges on testdb2.* to 'dbuser01'@'%';
grant select, delete, insert, update on testdb2.* to 'dbuser02'@'%';

# 권한 반영
flush privileges;

# 권한 확인
show grants for 'dbuser01'@'%'; 
show grants for 'dbuser02'@'%';