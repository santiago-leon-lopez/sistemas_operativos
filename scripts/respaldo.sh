#!/bin/bash

mkdir -p /srv/respaldos/ultimo

rsync -a /srv/proyecto/ /srv/respaldos/ultimo/
