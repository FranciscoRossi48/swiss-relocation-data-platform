create or replace table silver_country_indicators as
with raw_rows as (
    select
        rows.value as row
    from bronze_world_bank,
    json_each(payload, '$[1]') as rows
),
typed as (
    select
        row->'indicator'->>'id' as indicator_code,
        row->'indicator'->>'value' as indicator_name,
        row->>'countryiso3code' as country_code,
        cast(row->>'date' as integer) as year,
        cast(row->>'value' as double) as indicator_value
    from raw_rows
)
select *
from typed
where indicator_value is not null;
