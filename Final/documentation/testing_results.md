# Testing Results

Evidence that the pod automation, the RESTCONF task, and the config pipeline work as described. All device commands were run from the DEVASC VM against the real pod.

## 1. Ansible playbooks

Each screenshot shows the run and its PLAY RECAP with `failed=0` and `unreachable=0`.

### Playbook 01: verify connectivity
All five devices accepted the login and returned their uptime.

![Playbook 01 run](screenshots/Playbook_01_Run.png)

### Playbook 02: base configuration
Hostnames, interface IP addresses and descriptions, and the login banner are applied.

![Playbook 02 run](screenshots/Playbook_02_Run.png)

### Playbook 03: loopbacks and EIGRP
Loopback1 to Loopback3 and EIGRP AS 100 are configured on the three routers.

![Playbook 03 run](screenshots/Playbook_03_Run.png)

### Playbook 04: VLANs and trunks
VLANs 10 and 20 are created on both switches, the trunks are configured, and Router1 has the dot1Q subinterfaces.

![Playbook 04 run](screenshots/Playbook_04_Run.png)

### Playbook 05: network services
NTP (216.239.35.0) and buffered logging (16384) are configured on all five devices.

![Playbook 05 run](screenshots/Playbook_05_Run.png)

### Playbook 06: backups
Each device's running config is saved to the backups folder.

![Playbook 06 run](screenshots/Playbook_06_Run.png)

![Backup files](screenshots/Backups_Confirmation.png)

## 2. Verification on the devices

### EIGRP neighbors
Router1, Router2, and Router3 each show two EIGRP neighbors, which confirms the triangle formed.

![EIGRP neighbors](screenshots/EIGRP_Show_Command_Screenshot.png)

### VLANs and trunks on Switch1
VLANs 10 (Data) and 20 (Voice) exist, and Gi1/0/1 and Gi1/0/2 are trunking VLANs 1, 10, and 20.

![Switch1 VLANs and trunks](screenshots/SW1_Trunk_Commands_Confirmation.png)

### VLANs and trunks on Switch2
The same VLANs exist, and the inter-switch trunk on Gi1/0/1 is forwarding VLANs 1, 10, and 20.

![Switch2 VLANs and trunks](screenshots/SW2_Trunk_Commands_Confirmation.png)

### NTP and logging
The NTP server and buffered logging settings appear in the running configs.

![NTP and logging on the routers](screenshots/NTP_Show_commands_Confirmation.png)

![NTP and logging on the switches](screenshots/NTP_Logging.png)

### Ping across the pod
A ping between loopbacks on different routers succeeds, which shows EIGRP routing works end to end.

![Ping across the network](screenshots/Ping_Across_Network.png)

## 3. RESTCONF on Switch1

### GET in Postman
Reading the switch's interfaces returns 200 OK and the interface JSON.

![Postman GET](screenshots/RESTCONF_Get_Confirmation.png)

### PUT in Postman
Creating Loopback1 returns 201 Created.

![Postman PUT](screenshots/RESTCONF_Put_Confirmation.png)

### The switch shows the new loopback
Loopback1 (10.99.1.1) is up/up on Switch1, created through RESTCONF.

![Loopback1 on Switch1](screenshots/RESTCONF_Loopback1_Confirmation.png)

### GET in Python
restconf/restconf-get.py prints the 200 response and the interface JSON.

![Python GET](screenshots/RESTCONF_Python_Confirmation.png)

## 4. Config pipeline

### Docker
The generator image builds and runs, producing five device configs from devices.yml.

![Docker build and run](screenshots/Docker_Build_Confirmation.png)

### CI failure on a duplicate IP
A deliberately duplicated IP (10.1.1.1) fails the run with exit code 1.

![Failing CI run](screenshots/CIDI_Fail_Confirmation.png)

### CI success after the fix
After the duplicate is fixed, the next run passes.

![Passing CI run](screenshots/CIDI_Succeed_Confirmation.png)

### Generated configs uploaded as an artifact
The passing run uploads the device-configs artifact.

![CI artifact](screenshots/Device_Configs_Artifact.png)

## 5. Git workflow

### Branch and pull request
Changes were made on a branch and opened as a pull request.

![Branch and pull request](screenshots/Branch_and_Pull_Request_Screenshot.png)

### Merged pull request
The pull request was merged into main.

![Merged pull request](screenshots/Merged_Pull_Request.png)

## Notes
- NTP is configured on all devices, but the pod has no path to the internet, so the clocks do not synchronize. The configuration is what was verified.
- Playbooks 03 and 04 report one changed task on reruns. The resulting device configuration is the same each time.
