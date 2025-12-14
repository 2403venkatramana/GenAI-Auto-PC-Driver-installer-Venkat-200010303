
from typing import Any, Dict, List
from .provider import GenAIProvider
import json

class LocalStubProvider(GenAIProvider):
    def chat(self, message: str, context: Dict[str, Any]) -> str:
        return ("Stub response: I can help install or update drivers. "
                "Try 'update graphics driver' or provide an INF path.")

    def suggest_actions(self, message: str, devices: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        msg = message.lower()
        actions = []
        if 'scan' in msg:
            actions.append({'action': 'scan', 'notes': 'Run device and driver scan'})
            return actions
        # Simple keyword matching
        target_classes = []
        if 'graphics' in msg or 'gpu' in msg or 'video' in msg:
            target_classes.append('Display')
        if 'audio' in msg or 'sound' in msg:
            target_classes.append('Audio')
        if 'network' in msg or 'wifi' in msg or 'ethernet' in msg:
            target_classes.append('Net')
        if not target_classes:
            # default: update all present devices
            for d in devices:
                actions.append({'action': 'update', 'device_instance_id': d.get('InstanceId'),
                                'class': d.get('Class'), 'vendor': d.get('Manufacturer'),
                                'notes': 'Generic update request'})
            return actions
        for d in devices:
            if d.get('Class') in target_classes:
                actions.append({'action': 'update', 'device_instance_id': d.get('InstanceId'),
                                'class': d.get('Class'), 'vendor': d.get('Manufacturer'),
                                'notes': f"Update requested for class {d.get('Class')}"})
        return actions
