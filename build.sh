#!/bin/bash

docker build -f Dockerfile -t airpollution .
docker build -f Dockerfile.api -t airpollution_api .
docker build -f Dockerfile.test -t airpollution_test .
docker build -f Dockerfile.etl -t airpollution_etl .

