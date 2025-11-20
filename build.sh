#!/bin/bash

docker build -f Dockerfile -t hvv_los_2 .
docker build -f Dockerfile.api -t hvv_los_2_api .
docker build -f Dockerfile.test -t hvv_los_2_test .
docker build -f Dockerfile.etl -t hvv_los_2_etl .

