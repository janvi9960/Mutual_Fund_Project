-- 1. Top 5 Funds by AUM
SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV Per Month
SELECT
strftime('%Y-%m', date) AS Month,
AVG(nav) AS Average_NAV
FROM fact_nav
GROUP BY Month
ORDER BY Month;

-- 3. SIP Transactions
SELECT COUNT(*) AS Total_SIP
FROM fact_transactions
WHERE transaction_type = 'SIP';

-- 4. Transactions by State
SELECT state, COUNT(*) AS Total_Transactions
FROM fact_transactions
GROUP BY state
ORDER BY Total_Transactions DESC;

-- 5. Funds with Expense Ratio < 1%
SELECT scheme_name, expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 6. Top 5 Funds by 1-Year Return
SELECT scheme_name, return_1yr_pct
FROM fact_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

-- 7. Average Transaction Amount by Payment Mode
SELECT payment_mode,
AVG(amount_inr) AS Average_Amount
FROM fact_transactions
GROUP BY payment_mode;

-- 8. Total Transactions by Transaction Type
SELECT transaction_type,
COUNT(*) AS Total
FROM fact_transactions
GROUP BY transaction_type;

-- 9. Top 10 Schemes by NAV
SELECT amfi_code, nav
FROM fact_nav
ORDER BY nav DESC
LIMIT 10;

-- 10. Average Expense Ratio
SELECT AVG(expense_ratio_pct) AS Average_Expense_Ratio
FROM fact_performance;