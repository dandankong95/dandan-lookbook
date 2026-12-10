# -*- coding: utf-8 -*-
"""LUNEMOA 루네모아 마플샵 굿즈 목록
2026-12-08 16:00 마플샵 실제 페이지(https://marpple.shop/kr/dandankong_shop/products?cate_root_id=1)에서
상품명·가격·상품ID·이미지를 직접 읽어 정리한 값. 가격 단위: 원.
cat  = 마플샵 카테고리(의류/패션잡화/스마트폰/리빙)
mochi= 캐릭터 라인(똥머리모찌·보리랑치즈·눈꼬치)
look = 겨울·데일리 룩북 라인(입거나 들고 다니는 것)
tip  = 코디 제안 한 줄(단단룩 스타일 제안, 상품 스펙 아님)
"""

SHOP = "https://marpple.shop"
STORE = "dandankong_shop"

PRODUCTS = [
    dict(id="26127741", name="눈꼬치 차콜 미니 포인트 후드티", price=35900, cat="의류", mochi=True, look=True,
         tip="차콜 위에 흰 스니커즈만 더하면 완성", wh=(600, 600)),
    dict(id="26127722", name="겨울 눈꼬치 아크릴 키링", price=9900, cat="패션잡화", mochi=True, look=True,
         tip="에코백 손잡이에 달면 겨울 무드 한 끗", wh=(450, 450)),
    dict(id="26127701", name="겨울 눈꼬치 머그컵", price=17500, cat="리빙", mochi=True, look=False,
         tip="", wh=(600, 600)),
    dict(id="26127678", name="겨울 눈꼬치 스마트톡", price=12900, cat="스마트폰", mochi=True, look=True,
         tip="폰 케이스와 같은 톤으로 맞추기 좋아요", wh=(600, 600)),
    dict(id="26126826", name="[단단무드] 빈티지 플라워 가든 유광 범퍼케이스", price=22900, cat="스마트폰", mochi=False, look=True,
         tip="코트에 작은 꽃 한 송이 얹는 느낌", wh=(432, 432)),
    dict(id="26126738", name="[단단무드] 버터 크림 리본 체크 범퍼케이스", price=22900, cat="스마트폰", mochi=False, look=True,
         tip="크림·버터 톤 코디에 그대로", wh=(432, 432)),
    dict(id="26126694", name="[단단무드] 스타리 나이트 미니멀 레터링 젤리케이스", price=19900, cat="스마트폰", mochi=False, look=True,
         tip="투명 젤리라 어떤 코디에도 무해", wh=(432, 432)),
    dict(id="26124257", name="[단단무드] 문라이트 크림 그라데이션 폰케이스", price=19900, cat="스마트폰", mochi=False, look=True,
         tip="아이보리·베이지 룩에 은은하게", wh=(432, 432)),
    dict(id="26124253", name="[단단무드] 미드나잇 블랙 미니멀 레터링 폰케이스", price=19900, cat="스마트폰", mochi=False, look=True,
         tip="올블랙·네이비 코디에", wh=(432, 432)),
    dict(id="26124244", name="[단단무드] 버터 크림 체크 레터링 폰케이스", price=19900, cat="스마트폰", mochi=False, look=True,
         tip="체리 포인트 하나로 손끝이 화사해져요", wh=(432, 432)),
    dict(id="26122876", name="[단단콩] 보리랑치즈 Merry Christmas 윈터 틴케이스", price=12900, cat="리빙", mochi=True, look=False,
         tip="", wh=(600, 600)),
    dict(id="26117992", name="[단단콩] 똥머리모찌 2027 럭키 스마트톡", price=12900, cat="스마트폰", mochi=True, look=True,
         tip="새해 인사 다닐 때 폰만 봐도 웃음", wh=(600, 600)),
    dict(id="26117975", name="[단단콩] 보리랑치즈 겨울 눈송이 스마트톡", price=12900, cat="스마트폰", mochi=True, look=True,
         tip="민트 톤이라 겨울 니트와 잘 붙어요", wh=(600, 600)),
    dict(id="26117944", name="[단단콩] 똥머리모찌 2027 럭키 폰케이스", price=19900, cat="스마트폰", mochi=True, look=True,
         tip="크림 니트 입는 날 가장 잘 어울려요", wh=(432, 432)),
    dict(id="26107786", name="[단단콩] Cozy Winter Days 레터링 베이직 볼캡", price=19900, cat="의류", mochi=False, look=True,
         tip="네이비 자켓에 캡 하나로 포인트", wh=(600, 600)),
    dict(id="26107708", name="[단단콩] 달빛 초승달 라인아트 캔버스 에코백", price=16000, cat="패션잡화", mochi=False, look=True,
         tip="코트에 크로스로 메면 톤이 정리돼요", wh=(600, 600)),
    dict(id="26107685", name="[단단콩] 똥머리모찌 비니 패션 오버핏 기모 후드티", price=35900, cat="의류", mochi=True, look=True,
         tip="와이드 팬츠에 볼캡 하나 더하면 꾸안꾸", wh=(600, 600)),
    dict(id="26107675", name="[단단콩] Cozy Winter Days 화이트 레터링 오버핏 기모 후드티", price=35900, cat="의류", mochi=False, look=True,
         tip="코트 안에 받쳐 입기 좋은 무채색", wh=(600, 600)),
    dict(id="26107639", name="[단단콩] Cozy Winter Days 레터링 기모 맨투맨", price=29700, cat="의류", mochi=False, look=True,
         tip="연청 데님에 그대로 입기 좋아요", wh=(600, 600)),
    dict(id="26099459", name="[단단콩] 똥머리모찌 오늘도 화이팅 머그컵", price=17500, cat="리빙", mochi=True, look=False,
         tip="", wh=(600, 600)),
    dict(id="26098970", name="[단단콩] 이불 밖은 위험해 캔버스 에코백", price=19000, cat="패션잡화", mochi=False, look=True,
         tip="주말 장보기 가방으로 딱", wh=(600, 600)),
    dict(id="26098966", name="[단단콩] 출근 안 함 퇴근도 안 함 오버핏 기모 후드티", price=37900, cat="의류", mochi=False, look=True,
         tip="집에서도 밖에서도 같은 차림", wh=(600, 600)),
    dict(id="26098964", name="[단단콩] 고양이 난로 오버핏 기모 맨투맨", price=32900, cat="의류", mochi=False, look=True,
         tip="니트 대신 입어도 따뜻한 기모", wh=(600, 600)),
    dict(id="26085690", name="[단단콩] 올리브 리스 머그컵", price=17500, cat="리빙", mochi=False, look=False,
         tip="", wh=(600, 600)),
    dict(id="26085674", name="[단단콩] 고양이 낮잠 코스터 2개 세트", price=16000, cat="리빙", mochi=False, look=False,
         tip="", wh=(600, 600)),
    dict(id="26085655", name="[단단콩] 달빛드림 코스터 2개 세트", price=16000, cat="리빙", mochi=False, look=False,
         tip="", wh=(600, 600)),
    dict(id="26085620", name="[단단콩] 모닝 커피 브레이크 머그컵", price=17500, cat="리빙", mochi=False, look=False,
         tip="", wh=(600, 600)),
    dict(id="26085574", name="[단단콩] 봄 데이지 다발 코스터 2개 세트", price=16000, cat="리빙", mochi=False, look=False,
         tip="", wh=(600, 600)),
]

for p in PRODUCTS:
    p["url"] = f"{SHOP}/kr/{STORE}/products/{p['id']}"
    p["img"] = f"assets/p/{p['id']}.webp"
