import json

def create_routing_table():
    """Create a simple routing table for VLAN 73."""
    return {
        "192.168.73.1": "ECU1",
        "192.168.73.2": "ECU2",
        "192.168.73.3": "ECU3"
    }

def create_mac_ip_endpoints():
    """Create MAC/IP endpoint mappings for VLAN 73."""
    return {
        "00:1A:2B:3C:4D:5E": "192.168.73.1",
        "00:1A:2B:3C:4D:5F": "192.168.73.2",
        "00:1A:2B:3C:4D:60": "192.168.73.3"
    }

def create_service_notifier_subscriptions():
    """Create service notifier subscriptions for head-unit benches."""
    return {
        "ECU1": ["service1", "service2"],
        "ECU2": ["service2", "service3"],
        "ECU3": ["service1", "service3"]
    }

def demo() -> dict:
    """Run the demo functions and return a JSON-serialisable dict."""
    routing_table = create_routing_table()
    mac_ip_endpoints = create_mac_ip_endpoints()
    service_notifier_subscriptions = create_service_notifier_subscriptions()
    return {
        "routing_table": routing_table,
        "mac_ip_endpoints": mac_ip_endpoints,
        "service_notifier_subscriptions": service_notifier_subscriptions
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
