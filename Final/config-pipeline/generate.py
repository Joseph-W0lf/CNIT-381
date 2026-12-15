import ipaddress
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

BASE = Path(__file__).parent
OUT = BASE / "configs"


def validate(devices):
    errors = []
    seen = {}
    for dev in devices:
        for iface in dev["interfaces"]:
            label = f"{dev['name']} {iface['name']}"
            try:
                parsed = ipaddress.ip_interface(iface["ip"])
            except ValueError:
                errors.append(f"INVALID IP: {iface['ip']} on {label}")
                continue
            net = parsed.network
            if net.prefixlen < 31 and parsed.ip in (net.network_address, net.broadcast_address):
                errors.append(f"INVALID IP: {iface['ip']} on {label} is a network or broadcast address")
            key = str(parsed.ip)
            if key in seen:
                errors.append(f"DUPLICATE IP: {key} on {label} and {seen[key]}")
            else:
                seen[key] = label
    return errors


def main():
    data = yaml.safe_load((BASE / "devices.yml").read_text())
    devices = data["devices"]

    errors = validate(devices)
    if errors:
        print("Intent validation FAILED:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    env = Environment(loader=FileSystemLoader(str(BASE)), trim_blocks=True, lstrip_blocks=True)
    template = env.get_template("template.j2")
    OUT.mkdir(exist_ok=True)

    for dev in devices:
        for iface in dev["interfaces"]:
            parsed = ipaddress.ip_interface(iface["ip"])
            iface["address"] = str(parsed.ip)
            iface["netmask"] = str(parsed.netmask)
        (OUT / f"{dev['name']}.cfg").write_text(template.render(device=dev))
        print(f"Generated {dev['name']}.cfg")

    print(f"Intent valid. {len(devices)} configs written to {OUT}")


if __name__ == "__main__":
    main()
