with raw as (
  select * from {{ source('raw','satellite') }}
)
select id, latitude, longitude, timestamp, sensor_reading from raw
