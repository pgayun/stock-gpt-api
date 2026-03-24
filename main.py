from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title='Korea Market Summary API', version='1.0.0')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.get('/')
def root():
    return {'message': 'Korea Market Summary API is running'}

@app.get('/market-summary')
def market_summary():
    return {
        'date': '2026-03-24',
        'indices': {
            'kospi': {'value': 2750.12, 'change_pct': 1.23},
            'kosdaq': {'value': 890.55, 'change_pct': 2.14},
            'usdkrw': {'value': 1332.4, 'change_pct': -0.42}
        },
        'sectors': [
            {'name': '반도체', 'change_pct': 3.2},
            {'name': '바이오', 'change_pct': 2.8},
            {'name': '전력기기', 'change_pct': 2.4},
            {'name': '방산', 'change_pct': 1.9},
            {'name': '화장품', 'change_pct': 1.4}
        ],
        'themes': [
            {
                'name': '전력설비',
                'change_pct': 5.4,
                'leaders': ['HD현대일렉트릭', '효성중공업']
            },
            {
                'name': '유리기판',
                'change_pct': 4.1,
                'leaders': ['필옵틱스', '와이씨켐']
            },
            {
                'name': '비만치료제',
                'change_pct': 3.7,
                'leaders': ['펩트론', '인벤티지랩']
            }
        ],
        'top_gainers': [
            {'name': '예시종목A', 'change_pct': 18.2},
            {'name': '예시종목B', 'change_pct': 15.6},
            {'name': '예시종목C', 'change_pct': 12.4}
        ],
        'top_turnover': [
            {'name': '삼성전자'},
            {'name': 'SK하이닉스'},
            {'name': '에코프로비엠'}
        ],
        'note': '외국인 수급이 반도체와 전력설비에 집중된 흐름입니다.'
    }
