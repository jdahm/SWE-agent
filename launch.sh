#!/bin/bash

echo $1
echo $2

server="ethans@$1-cs-aus-$2"

echo $server
scp -r .beaker $server:~/
echo "beaker session create --bare --mount weka://oe-adapt-default=/data/ --budget ai2/allennlp --host-networking --workdir /data/ethans/ --cpus 120"
echo "source .bashrc && cd SWE-agent && bash swebench-anthropic.sh"
ssh $server -t /bin/bash