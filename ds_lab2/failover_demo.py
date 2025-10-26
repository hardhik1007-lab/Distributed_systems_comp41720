# failover_demo.py

This script prints step-by-step commands to simulate primary failure using Docker,
and what to observe. Running privileged admin commands like replSetStepDown may
require proper roles; so we provide Docker-based steps.

from utils import get_client

def main():
    print("=== Failover Simulation (Leader-Follower) ===")
    print("1) Find current PRIMARY:")
    print('   docker exec -it mongo1 mongosh --eval "rs.status().members"')
    print("   Look for stateStr: 'PRIMARY'. Suppose it's mongo1.")
    print("2) Stop the primary container:")
    print("   docker stop mongo1")
    print("3) Immediately try reads/writes from your app:")
    print("   - Reads with readPreference=secondaryPreferred should keep working (may be stale briefly).")
    print("   - Writes will fail until a new primary is elected.")
    print("4) Watch replica set status until a new primary is elected:")
    print('   docker exec -it mongo2 mongosh --eval "rs.status().members"')
    print("5) Start the old primary again:")
    print("   docker start mongo1")
    print("6) Note any downtime and whether any writes were lost. With writeConcern=majority, acknowledged writes are preserved.")
    print("Capture console output as evidence for your report.")
    print("=============================================")

if __name__ == '__main__':
    main()