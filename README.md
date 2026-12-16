# CNIT-381
Weekly labs for CNIT-381

## Week 1
Created the repository, configured Git, cloned it locally, and made my first commit.

## Week 2
Practiced team Git collboration with a partner: feature branches, pull requests, code review, and resolving a merge conflict on a shared network inventory site.

## Week 3
Containerized a duplicate-IP checker with Docker and published the image to Docker Hub.

## Week 4
Built a network config pipeline: an intent file plus a generator, containerized, with CI/CD that regenerates and validates the configs on every change.

## Week 5
Called the GitHub REST API from Python to read my repo and create an issue.

## Week 6
Created a Python checker for our IP Address plan, packaged in Docker, and ran it via GitHub Actions on a push or pull which open an issue when the API has errors.

**REPO:** https://github.com/Joseph-W0lf/IP-Plan-Check

**What I Learned:** There are so many different things that you can do in the networking and computer science world. They all have different ways that they can interact with each other to create this cohesive architecture that function like a well oiled machine. Building programs and packaging them in Docker for GitHub to run are some skills that I'll most likely be using in my future at some point. I'm excited to learn more and see how they interact with other programs that I've yet to learn.

**Challenges:** I mostly have difficulties with GitHub authentication because I try to run both my school and personal account on the same device and SSH between the two. It causes some issues with Windows Credential Manager and my push and pull requests.

## Week 8
Configured OSPF manually, then ran a playbook to automate it. Wrote my own playbook to back up configs.

**What I Learned:** CML and Ansible are super cool, they are very useful for creating your own networks and trying things out. I look forward to learning more about it in the future.

## Week 9
Built a CML topology, bootstrapped devices by hand, and then used Ansible to automate

**What I Learned:** Ansible is pretty cool, it's very useful for checking to make sure that your scripts run unchanged and are reliable.

## Week 10

Moved from CML to DEVASC VM and CSR1000v, set up hosts inventory and ansible.cfg, backed up the config, and configured IPv6.

**What I learned:** DEVASC and CSR is more confusing than CML is. Not much else to it.

## Week 11

Enabled RESTCONF on the device, then read and changed its config with Postman and a Python script.

**What I Learned:** RESTCONF is actually quite fun to use with Postman. I really enjoy that you're able to see the result of your commands in the same place that you send them.


## Week 12
Built a Streamlit web app on CML with two pages: An AI agent page (couldn't run without the API key) and a live dashboard showing real interface status' pulled from R1, R2, and SW1, using netmiko.

**What I Learned:** The live statistics provided by the agent is very cool, and I could see it being incredibly useful in a production environment. Especially if you want to see the status of your whole network at a glance. I wish I was able to run the API key as I think that would've been cool, but that's alright.


# CNIT 381 Final Project: Automating a Real Network

**Team:** Joseph Wolf - Solo Team

## Description
This project automates a pod of three Cisco ISR 4331 routers and two Catalyst 3650 switches using Ansible from the DEVASC VM. Six numbered playbooks verify connectivity, apply the base configuration, EIGRP, VLANs and trunks, and NTP and logging, and then back up every device. A Python script reads Switch1's interfaces over RESTCONF, and a Git, Docker, and GitHub Actions pipeline validates the network's intended IP addressing on every push, failing on duplicate or invalid addresses.

## Requirements
- DEVASC VM with Ansible 2.9, Python 3, and Docker
- The pod reachable from the VM on 192.168.100.0/24 (`~/pod-net.sh` restores the VM's address and routes after a reboot)

## How to run
From the `Final/` folder, in order (each prompts for the device password):

```
ansible-playbook playbooks/01_verify_connectivity.yml -k
ansible-playbook playbooks/02_base_config.yml -k
ansible-playbook playbooks/03_eigrp_config.yml -k
ansible-playbook playbooks/04_vlan_config.yml -k
ansible-playbook playbooks/05_services_config.yml -k
ansible-playbook playbooks/06_backup_config.yml -k
```

RESTCONF read: `python3 restconf/restconf-get.py`

Pipeline, locally: `cd config-pipeline && docker build -t config-pipeline . && docker run --rm config-pipeline`

## What each piece does
- **01_verify_connectivity.yml:** confirms Ansible can log in to all five devices.
- **02_base_config.yml:** sets hostnames, interface IPs and descriptions, and a login banner.
- **03_eigrp_config.yml:** configures three loopbacks per router and EIGRP AS 100.
- **04_vlan_config.yml:** creates VLANs 10 and 20, configures the trunks, and adds Router1's subinterfaces.
- **05_services_config.yml:** sets NTP to 216.239.35.0 and buffered logging to 16384.
- **06_backup_config.yml:** saves each running config into `backups/`.
- **restconf/restconf-get.py:** reads Switch1's interfaces through RESTCONF.
- **config-pipeline/:** `devices.yml` holds the network intent, `generate.py` validates it and renders configs, the Dockerfile runs it in a container, and `.github/workflows/network-ci.yml` runs it on every push.

## Documentation
White paper, network diagram, and testing results are in `documentation/`.
