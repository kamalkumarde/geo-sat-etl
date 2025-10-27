with staged as (
  select * from {{ ref('staging_satellite') }}
)
select date_trunc('day', timestamp) as day, count(*) as num_records, avg(sensor_reading) as avg_sensor from staged group by 1
