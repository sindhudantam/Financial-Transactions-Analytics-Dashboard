

-- 1. KPI Calculation: Failed Transaction Rate by Bank
SELECT 
    BankName,
    COUNT(TransactionID) as Total_Trans,
    SUM(CASE WHEN Status = 'Failed' THEN 1 ELSE 0 END) as Failed_Trans,
    (SUM(CASE WHEN Status = 'Failed' THEN 1 ELSE 0 END) * 100.0 / COUNT(TransactionID)) as Failure_Rate_Pct
FROM Transactions
GROUP BY BankName
ORDER BY Failure_Rate_Pct DESC;

-- 2. Window Function: Moving Average for Anomaly Detection
-- Logic: Flag transactions that are 2x higher than the user's average
WITH UserStats AS (
    SELECT 
        TransactionID,
        CustomerID,
        Amount,
        AVG(Amount) OVER (PARTITION BY CustomerID) as Avg_User_Amount
    FROM Transactions
)
SELECT 
    *,
    CASE WHEN Amount > (Avg_User_Amount * 2) THEN 'Anomaly' ELSE 'Normal' END as Risk_Flag
FROM UserStats
WHERE Amount > (Avg_User_Amount * 2);

-- 3. Cross-Border Flow Analysis
SELECT 
    Region,
    SUM(Amount) as Total_Volume,
    COUNT(CASE WHEN IsCrossBorder = 1 THEN 1 END) as CrossBorder_Count
FROM Transactions
GROUP BY Region;
