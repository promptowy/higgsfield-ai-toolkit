# 힉스필드 AI (Higgsfield AI) 가격, 무료 플랜, Genjutsu & 사용법 가이드

> **안내:** 이 문서는 비공식 커뮤니티 오픈소스 가이드입니다. 아래 `higgsfield.ai` 링크에는 제휴 매개변수(`?fpr=promptowy`)가 포함되어 있으며 추가 비용은 발생하지 않습니다.

## 힉스필드 AI 공식 바로가기 (제휴 링크)
- [힉스필드 공식 가격표 확인](https://higgsfield.ai/pricing?fpr=promptowy&fp_sid=gh-tk-ko-pricing) — Starter($19), Plus(월 $59 / 연간 $30), Ultra(3,000~9,000 크레딧)
- [Higgsfield Genjutsu 모션/캐릭터 교체](https://higgsfield.ai/genjutsu?fpr=promptowy&fp_sid=gh-tk-ko-genjutsu) · [공식 사용법](https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-genjutsu?fpr=promptowy&fp_sid=gh-tk-ko-genjutsu-hc)
- [Virality Predictor (15초 쇼츠 바이럴 점수 예측)](https://higgsfield.ai/apps/virality-predictor?fpr=promptowy&fp_sid=gh-tk-ko-viral)
- [Higgsfield Face Swap (사진 2크레딧)](https://higgsfield.ai/apps/face-swap?fpr=promptowy&fp_sid=gh-tk-ko-faceswap)
- [Higgsfield MCP (Claude / ChatGPT 연동)](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp?fpr=promptowy&fp_sid=gh-tk-ko-mcp)
- [무료 플랜 포함 내용](https://higgsfield.ai/creator-hub/help-center/plans/what-does-the-free-plan-include?fpr=promptowy&fp_sid=gh-tk-ko-free) · [크레딧 작동 방식](https://higgsfield.ai/creator-hub/help-center/credits/how-credits-work?fpr=promptowy&fp_sid=gh-tk-ko-credits) · [구독 해지 방법](https://higgsfield.ai/creator-hub/help-center/refunds/how-do-i-cancel-my-subscription?fpr=promptowy&fp_sid=gh-tk-ko-cancel)

## 요금제 요약 (미국 달러 기준, 공식 `pricing.md` 자동 동기화)

| 플랜 | 월 크레딧 | 월간 결제 (정가) | 연간 결제 (월 환산) |
|---|---:|---|---|
| Free | 0 | 무료 (월간 크레딧 없음) | 무료 |
| Starter | 270 | $19/월 | $19/월 ($228/년) |
| Plus | 1,200 | 첫 달 $47, 이후 $59/월 | $30/월 ($360/년) |
| Ultra 3k | 3,000 | 첫 달 $79, 이후 $129/월 | $45/월 ($540/년) |

**핵심 주의사항:** Unlimited(무제한) 및 무료 생성 혜택은 **웹 브라우저(`higgsfield.ai`)에서만 적용**되며, MCP/CLI/Canvas에서는 항상 크레딧이 차감됩니다.

## 크레딧 계산기 실행
```bash
python tools/hf_cost.py --plan plus --billing regular-monthly --clips 20
```
