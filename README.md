# intro

- Uses faker to emulate a db of fake employees
- Uses fastapi to emulate a typical api to give this information back.

The api allows users to specify a date range and has pagination. Nothing fancy, very bog standard affair. 

## Usage
- run `uv run generate-data` to generate some fake data
- run `uv run fake-api` to spin up the fake api

Then query the endpoint using whatever tool you use. (postman useful for testing)

## Example
`GET {URL}:{PORT}/employees?startDate=2020-01-01&endDate=2024-12-31&page=1&pageSize=100`

Result using postman:
![1776936364725](image/README/1776936364725.png)

