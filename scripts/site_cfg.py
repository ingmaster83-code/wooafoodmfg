# -*- coding: utf-8 -*-
"""우아식품제조 사이트 설정 (공통 템플릿 _tpl_localdata 사용)"""
import re
SLUG = 'wooafoodmfg'
BRAND = '우아식품제조'
SRC_KEY = 'food_manufacturing_processors'
SOURCES = []
NOUN = '식품제조업체'
NOUN_LIST = '식품제조가공업체'
DETAIL = True
LD_TYPE = 'LocalBusiness'
TYPES = ['식품제조가공업', '기타 식품제조가공업', '도시락제조업']
H1 = '전국 식품제조가공업체 찾기'
HERO = '전국 식품제조가공업체 3만 곳의 주소·전화번호를 지역별로 확인하세요'
SEARCH_PH = '지역 검색 (예: 김해시 진영읍, 안성시 일죽면)'
TITLE_HOME = '전국 식품제조가공업체 찾기 %s곳 - 지역별 주소·전화번호 | 우아식품제조'
DESC_HOME = '전국 식품제조가공업체 %s곳의 이름·주소·전화번호·시설 규모를 시군구·읍면동별로 정리했습니다.'
NOTE = '이 정보는 행정안전부 인허가 데이터(공공데이터포털 LOCALDATA)에서 영업/정상으로 등록된 식품제조가공업 업소입니다. 폐업·이전 반영에 시차가 있고 취급 품목·판매처 정보는 제공되지 않으니 거래 전에 직접 확인하세요.'
SOURCE_FAQ = '행정안전부가 공공데이터포털(LOCALDATA)에 공개한 식품제조가공업 인허가 데이터에서 영업/정상 상태인 업소를 정리했습니다.'
NO_PRICE_FAQ = '제공되지 않습니다. 인허가 데이터에는 이름·주소·전화번호·시설 규모 등만 있어 취급 품목과 판매처는 업체에 직접 확인하세요.'
GUIDE_TITLE = '식품제조가공업체 확인 방법'
GUIDE_DESC = '식품제조가공업체 정보를 찾고 활용할 때 확인할 점을 정리했습니다.'
GUIDE_HTML = '<h2 class="group-title">1. 찾는 방법</h2><ol class="lead"><li><a href="/region/">지역별</a>에서 시도·시군구·읍면동을 고릅니다.</li><li>업체를 눌러 주소·전화번호·시설 규모를 확인합니다.</li></ol><h2 class="group-title">2. 알아둘 점</h2><ul class="lead"><li>식품제조가공업은 식품위생법에 따라 영업 등록 또는 허가를 받아야 하는 업종입니다.</li><li>제품 정보와 거래 조건은 업체에 직접 문의하세요.</li><li>식품 위생·리콜 정보는 <a href="https://wooarecall.wooahouse.com">우아리콜</a>에서 확인할 수 있습니다.</li></ul>'
ABOUT = '우아식품제조는 행정안전부가 공공데이터포털(LOCALDATA)에 공개한 <b>식품제조가공업 인허가 데이터</b> 중 영업/정상 상태인 업소를 정리합니다. 시설 규모(소재지 면적)가 있는 업소는 상세에 표시합니다. 취급 품목·제품·판매처는 제공되지 않으며 매월 새로 받아 갱신합니다.'


def classify(r, name):
    v = (r.get("위생업태명") or r.get("업태구분명") or "").strip()
    if "도시락" in v:
        return "도시락제조업"
    if v.startswith("기타"):
        return "기타 식품제조가공업"
    return "식품제조가공업"


def extras(r):
    out = {}
    try:
        a = float((r.get("소재지면적") or "").strip())
    except ValueError:
        a = 0
    if a > 0:
        out["소재지 면적"] = "%g㎡" % round(a, 1)
    try:
        b = float((r.get("시설총규모") or "").strip())
    except ValueError:
        b = 0
    if b > 0:
        out["시설 총규모"] = "%g㎡" % round(b, 1)
    return out
