SELECT
    'P1' AS priority,
    '필수 선택 수가 실제 옵션 수보다 큼' AS issue,
     'modifier_groups' AS table_name,
    mg.id AS target_id,
    NULL AS reference_id,
    '옵션 연결 또는 최소 선택 수 확인' AS action
FROM modifier_groups AS mg
LEFT JOIN modifier_options AS mo
    ON mg.id = mo.modifier_group_id
WHERE mg.min_selection IS NOT NULL
GROUP BY mg.id, mg.min_selection
HAVING mg.min_selection > COUNT(mo.id)

UNION ALL

SELECT
    'P2' AS priority,
    '존재하지 않는 세부 옵션 참조' AS issue,
    'order_item_modifiers' AS table_name,
    oim.id AS target_id,
    oim.modifier_option_id AS reference_id,
    '옵션 ID 확인' AS action
FROM order_item_modifiers AS oim
LEFT JOIN modifier_options AS mo
    ON oim.modifier_option_id = mo.id
WHERE mo.id IS NULL

UNION ALL

SELECT
    'P2' AS priority,
    '존재하지 않는 주문상품 참조' AS issue,
    'order_item_modifiers' AS table_name,
    oim.id AS target_id,
    oim.order_item_id AS reference_id,
    '주문상품 ID 확인' AS action
FROM order_item_modifiers AS oim
LEFT JOIN order_items AS oi
    ON oim.order_item_id = oi.id
WHERE oi.id IS NULL

UNION ALL

-- 데이터 제공처가 정의한 메뉴 가격 정상 범위는 0~22
SELECT
    'P2' AS priority,
    '메뉴 가격 결측 또는 범위 오류' AS issue,
    'menu_items' AS table_name,
    mi.id AS target_id,
    NULL AS reference_id,
    '메뉴 가격 확인' AS action
FROM menu_items AS mi
WHERE mi.price IS NULL
   OR mi.price < 0
   OR mi.price > 22;