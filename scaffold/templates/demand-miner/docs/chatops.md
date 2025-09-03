# ChatOps stubs for demand-miner
- /health demand-miner
- /run <playbook> --params ... --dry-run
- /deploy demand-miner@0.1.0 --channel=edge --canary=20
- /promote demand-miner --from=edge --to=stable
- /rollback demand-miner --to=last_green
