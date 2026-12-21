use bookdb;

/* 조인 연습문제 */


#1. 모든 도서에 대하여 도서의 도서번호, 도서명, 출판사명 출력
select bookNo, bookName, pubName
	from book B
    join publisher P
    on B.pubNo = P.PubNo;
    

#2. '서울 출판사'에서 출간한 도서의 도서명, 저자명, 출판사명 출력(조건에 출판사명 사용)
select bookName, bookAuthor, pubName
	from book B 
    join publisher P 
    on B.pubNo = P.PubNo
    where P.pubName = '서울 출판사';
  

#3. '정보출판사'에서 출간한 도서 중 판매된 도서의 도서명 출력
#   (중복된 경우 한 번만 출력) (조건에 출판사명 사용)
select B.bookName
	from book B 
	join booksale BS on B.bookNo = BS.bookNo
    join publisher P on B.pubNo = P.pubNo where P.pubName = '정보출판사';

    
#4. 도서가격이 30,000원 이상인 도서를 주문한 고객의 
#   고객명, 도서명, 도서가격, 주문수량 출력
select BC.clientName, B.bookName, B.bookPrice, BS.bsQty
	from bookclient BC
    join booksale BS on BC.clientNo = BS.clientNo
    join book B on BS.bookNo = B.bookNo
    where bookPrice >= 30000;

    
#5. '안드로이드 프로그래밍' 도서를 구매한 고객에 대하여
#   도서명, 고객명, 성별, 주소 출력 (고객명으로 오름차순 정렬)
select B.bookName, BC.clientName, BC.clientGender, BC.clientAddress
	from booksale BS
    join bookclient BC on BS.clientNo = BC.clientNo
    join book B on BS.bookNo = B.bookNo
    where B.bookName = '안드로이드 프로그래밍'
    order by BC.clientName;


#6. '도서출판 강남'에서 출간된 도서 중 판매된 도서에 대하여 '총 매출액' 출력
select P.pubName, sum(BS.bsQty * B.bookprice) as '총 매출액' 
	from book B 
	join publisher P on B.pubNo = P.pubNo 
	join bookSale BS on B.bookNo = BS.bookNo
	where P.pubName = '도서출판사 강남';
	


#7. '서울 출판사'에서 출간된 도서에 대하여 
#   판매일, 출판사명, 도서명, 도서가격, 주문수량, 주문액 출력 -> 서울출판사 없어서 좋은출판사로
select BS.bsDate, P.pubName, B.bookName, B.bookPrice, BS.bsQty, 
	B.bookPrice * BS.bsQty  as 주문금액
	from book B 
	join publisher P on B.pubNo = P.pubNo
    join booksale BS on B.bookNo = BS.bookNo
    where P.pubname = '좋은출판사';



#8. 판매된 도서에 대하여 도서별로 도서명, 총 주문 수량 출력
select B.bookName, sum(BS.bsQty) as 총주문수량
	from book B
    join booksale BS on B.bookNo = BS.bookNo
    group by B.bookName;


#9. 판매된 도서에 대하여 고객별로 고객명, 총구매액 출력
#   (총구매액이 100,000원 이상인 경우만 해당)
select BC.clientName, sum(BS.bsQty * B.bookPrice) as 총구매액
	from book B 
    join booksale BS on B.bookNo = BS.bookNo
    join bookclient BC on BS.clientNo = BC.clientNo
    group by BC.clientName
    having 총구매액 >= 100000;


#10. 판매된 도서 중 '도서출판 강남'에서 출간한 도서에 대하여 
#    고객명, 주문일, 도서명, 주문수량, 출판사명 출력
select BC.clientName, BS.bsDate, B.bookName, BS.bsQty, P.pubName
	from book B 
	join publisher P on B.pubNo = P.pubNo
    join booksale BS on B.bookNo = BS.bookNo
    join bookclient BC on BS.clientNo = BC.clientNo
    where P.pubname = '도서출판사 강남';

-- -------------------------------

/* 서브쿼리 연습문제 */

#1. 호날두(고객명)가 주문한 도서의 총구매량 출력
select sum(bsQty) as 총구매량 
	from booksale 
    where clientNo = (select clientNo
						from bookclient where clientName = '호날두');
                            

#2. '종로출판사'에서 출간한 도서를 구매한 적이 있는 고객명 출력 -> 종로출판사 없어서 정보출판사로
select BC.clientName from bookclient BC
    where BC.clientNo in (
		select BS.clientNo from booksale BS
			where BS.bookNo in (select B.bookNo from book B
								where B.pubNo = (select P.pubNo from publisher P
													where P.pubName = '정보출판사')));

#3. 베컴이 주문한 최고 주문수량 보다 더 많은 도서를 구매한 고객명 출력
select distinct BC.clientName 
	from bookclient BC
	join bookSale BS on BC.clientNo = BS.clientNo
    where BS.bsQty > (select max(bsQty) 
						from booksale BS 
						join bookclient BC on BS.clientNo = BC.clientNo
                        where BC.clientName = '베컴');

#4. 서울에 거주하는 고객에게 판매한 도서의 총 판매량 출력
select sum(BS.bsQty) as 총판매량
	from booksale BS
	join bookclient BC on BS.clientNo = BC.clientNo
		where BS.clientNo in (select clientNo 
								from bookclient where clientAddress = '서울');

#5. '정보출판사'에서 출간한 도서를 구매한 적이 있는 고객명 출력
select BC.clientName from bookclient BC
    where BC.clientNo in (
		select BS.clientNo from booksale BS
			where BS.bookNo in (select B.bookNo from book B
								where B.pubNo = (select P.pubNo from publisher P
													where P.pubName = '정보출판사')));