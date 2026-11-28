# Data Quality Decisions

## 1. Technician Visit Recommendation

I recommend sending the technician to **S06 – South Hills Fire Station** first.

The maintenance log states that the battery was replaced and the logger was rebooted on 24 March 2025. Around this date, I found 36 timestamps with duplicate records containing different measurements. The GPS file also contains inconsistent time alignment, with some records showing different GPS times for the same logger timestamps.

I recommend checking the logger clock, timezone, GPS synchronization, battery connection and original stored records. I selected S06 because its timing and measurement problems may affect the reliability of multiple weather observations.

S07 would be my second choice because its wind speed decreased after an anemometer replacement with a different brand. However, natural changes in wind conditions could also explain the decrease. S06 has stronger evidence of a data-recording problem.

## 2. Least Certain Finding

My least certain finding is the wind speed concern at **S07**.

The maintenance log says that cracked anemometer cups were replaced with a different brand on 26 March. The daily average wind speed decreased from 10.49 km/h on 25 March to 6.15 km/h on 26 March and 2.23 km/h on 27 March.

This may indicate that the replacement sensor behaves differently. However, wind conditions can naturally change, so I cannot confirm that the sensor caused the decrease.

A technician could compare the sensor with a calibrated reference instrument under the same wind conditions. Until then, I recommend keeping the data but marking it for inspection.

## 3. AI Mistakes and How I Identified Them

One initial approach suggested using Pandas for dataset analysis. However, importing Pandas failed because Windows Application Control blocked a required library. I checked the error message and switched to Python's built-in CSV module instead.

Another point requiring correction was the interpretation of S06 GPS timing. The initial interpretation suggested a simple six-hour offset. By checking the original NMEA records and comparing logger timestamps, I found duplicate and inconsistent time mappings. Therefore, I avoided automatically shifting the timestamps without further verification.

These checks helped me avoid making unsupported corrections.

## 4. Scaling the Checker to 500 Stations

For 500 stations, I would improve the checker by processing files station by station instead of loading all records into memory together. I would also add structured logging, error handling, automated tests and a summary of issues by station and channel.

I would automate clear checks such as invalid humidity values, missing timestamps and identical duplicates. Conflicting duplicates, unusual sensor changes and GPS timing problems should be sent for manual review.

I would not automatically correct uncertain measurements or interpolate long missing periods. Original data should always be preserved.

## 5. Estimated Solar Noon at S04 on 20 March 2025

S04 is located at longitude **105.146° W** (longitude = -105.146°).

The approximate mean solar noon in UTC is:

12:00 - (-105.146 / 15)

= 12:00 + 7 hours 0.6 minutes

= approximately 19:00 UTC.

The equation of time on 20 March is approximately -8 minutes. Applying this correction:

Apparent solar noon ≈ 19:00 + 8 minutes

Therefore, the Sun would be highest in the sky at approximately **19:08 UTC on 20 March 2025**.

This estimate is useful for checking whether the timing of the station's solar radiation measurements is reasonable. Solar radiation would generally be expected to reach its daily peak near local solar noon, depending on clouds and weather conditions.