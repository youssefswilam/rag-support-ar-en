# Results on the test questions

| Search | Language | Questions | Right section first | In top 3 |
|---|---|---|---|---|
| keyword | English | 15 | 67% | 80% |
| keyword | Formal Arabic | 9 | 78% | 78% |
| keyword | Egyptian Arabic | 9 | 33% | 44% |
| keyword | **All** | 33 | 61% | 70% |
| meaning | English | 15 | 60% | 87% |
| meaning | Formal Arabic | 9 | 78% | 100% |
| meaning | Egyptian Arabic | 9 | 0% | 33% |
| meaning | **All** | 33 | 48% | 76% |
| hybrid | English | 15 | 67% | 93% |
| hybrid | Formal Arabic | 9 | 78% | 100% |
| hybrid | Egyptian Arabic | 9 | 22% | 56% |
| hybrid | **All** | 33 | 58% | 85% |

Refusal limit chosen on the tune questions: 0.42

- Covered questions answered: 28 of 33
- Other questions refused: 10 of 12

## Mistakes (hybrid search)

- how long will I wait for my order in Aswan? - expected `shipping/delivery-time`, got `payment/card-declined` (in top 3)
- is shipping free if I buy enough? - expected `shipping/delivery-cost`, got `orders/cancel-order` (in top 3)
- did my parcel leave the warehouse yet? - expected `shipping/tracking`, got `orders/missing-item` (in top 3)
- when do I get my money back? - expected `returns/refund-time`, got `returns/return-window` (in top 3)
- which cards do you take? - expected `payment/methods`, got `offers/gift-card` (not in top 3)
- هل يمكن إرجاع بطاقة هدايا؟ - expected `returns/not-returnable`, got `offers/gift-card` (in top 3)
- ما مواعيد عمل خدمة العملاء؟ - expected `support/contact`, got `shipping/delivery-time` (in top 3)
- عايز أرجع الجزمة - expected `returns/return-window`, got `payment/installments` (in top 3)
- الحاجة وصلت مكسورة - expected `returns/damaged-item`, got `payment/installments` (not in top 3)
- هو الشحن بياخد كام يوم - expected `shipping/delivery-time`, got `shipping/delivery-cost` (in top 3)
- ممكن أقسط الموبايل - expected `payment/installments`, got `account/change-phone` (not in top 3)
- عايز أمسح الأكونت بتاعي - expected `account/delete-account`, got `payment/installments` (in top 3)
- النقط بتاعتي بكام - expected `offers/points`, got `payment/installments` (not in top 3)
- السماعة عطلت بعد شهرين - expected `support/warranty`, got `returns/refund-time` (not in top 3)
- Wrongly refused: my mug arrived broken
- Wrongly refused: I picked size M but I need L
- Wrongly refused: can I use two coupons together?
- Wrongly refused: is water damage covered on my phone?
- Wrongly refused: لم أكن في المنزل عند وصول المندوب
- Should have been refused: الجو عامل ايه بكرة
- Should have been refused: مين كسب الماتش امبارح
