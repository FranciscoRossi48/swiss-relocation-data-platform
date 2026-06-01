create or replace table silver_city_climate as
select
    payload->>'city' as city,
    cast(payload->>'latitude' as double) as latitude,
    cast(payload->>'longitude' as double) as longitude,
    payload->>'source' as source,
    cast(payload->'annual'->>'avg_temperature_c' as double) as avg_temperature_c,
    cast(payload->'annual'->>'annual_precipitation_mm' as double) as annual_precipitation_mm,
    cast(payload->'annual'->>'rainy_days' as integer) as rainy_days
from bronze_city_climate;
