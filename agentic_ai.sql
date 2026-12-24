USE ab_test;

WITH ranked AS (
    SELECT version, sum_gamerounds, retention_7,
           NTILE(4) OVER (ORDER BY sum_gamerounds, userid) AS quartile
    FROM cookie_cats
),
summary AS (
    SELECT quartile, version,
           COUNT(*) AS users,
           MIN(sum_gamerounds) AS min_rounds,
           MAX(sum_gamerounds) AS max_rounds,
           ROUND(AVG(retention_7)*100, 2) AS day7_pct
    FROM ranked
    GROUP BY quartile, version
)
SELECT *,
       ROUND(day7_pct - LAG(day7_pct) OVER
             (PARTITION BY quartile ORDER BY version), 2) AS diff_vs_gate30
FROM summary
ORDER BY quartile, version;