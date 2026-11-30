from src.main import create_routing_table, create_mac_ip_endpoints, create_service_notifier_subscriptions, demo

def test_create_routing_table():
    expected = {
        "192.168.73.1": "ECU1",
        "192.168.73.2": "ECU2",
        "192.168.73.3": "ECU3"
    }
    assert create_routing_table() == expected

def test_create_mac_ip_endpoints():
    expected = {
        "00:1A:2B:3C:4D:5E": "192.168.73.1",
        "00:1A:2B:3C:4D:5F": "192.168.73.2",
        "00:1A:2B:3C:4D:60": "192.168.73.3"
    }
    assert create_mac_ip_endpoints() == expected

def test_create_service_notifier_subscriptions():
    expected = {
        "ECU1": ["service1", "service2"],
        "ECU2": ["service2", "service3"],
        "ECU3": ["service1", "service3"]
    }
    assert create_service_notifier_subscriptions() == expected

def test_demo():
    expected = {
        "mac_ip_endpoints": {
            "00:1A:2B:3C:4D:5E": "192.168.73.1",
            "00:1A:2B:3C:4D:5F": "192.168.73.2",
            "00:1A:2B:3C:4D:60": "192.168.73.3"
        },
        "routing_table": {
            "192.168.73.1": "ECU1",
            "192.168.73.2": "ECU2",
            "192.168.73.3": "ECU3"
        },
        "service_notifier_subscriptions": {
            "ECU1": ["service1", "service2"],
            "ECU2": ["service2", "service3"],
            "ECU3": ["service1", "service3"]
        }
    }
    assert demo() == expected
