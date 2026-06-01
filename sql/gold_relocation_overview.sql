create or replace table gold_relocation_overview as
select
    year,
    max(case when indicator_code = 'NY.GDP.PCAP.CD' then indicator_value end) as gdp_per_capita_usd,
    max(case when indicator_code = 'FP.CPI.TOTL.ZG' then indicator_value end) as inflation_annual_pct,
    max(case when indicator_code = 'SL.UEM.TOTL.ZS' then indicator_value end) as unemployment_pct,
    max(case when indicator_code = 'SP.POP.TOTL' then indicator_value end) as population,
    max(case when indicator_code = 'SM.POP.NETM' then indicator_value end) as net_migration
from silver_country_indicators
group by 1;
