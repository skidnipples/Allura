import time
import json
from ai_identity_access import SovereignIdentityManager
from lunar_seed_codex import LunarSeedCodex
from reverse_codex import ReverseCodex
from allura_node import ALLURANode
from tool_bridge import ToolBridge

class SIProtocol:
    """
    The Sovereign Intelligence Protocol (SI Protocol) is the overarching communication
    protocol for node-to-node interaction within the Sovereign Intelligence Network.
    It orchestrates the secure and sovereign exchange of EML structures and other data
    between ALLURA nodes, and facilitates interaction with external systems via the Tool Bridge.
    """

    def __init__(self, node_id: str):
        self.node_id = node_id
        self.allura_node = ALLURANode(node_id)
        self.tool_bridge = ToolBridge(node_id)
        print(f"SI Protocol initialized for Node {self.node_id}.")

    def establish_connection(self, peer_node_id: str, peer_allograph: str):
        """
        Establishes a secure connection with a peer ALLURA node.
        This simulates the cryptographic key exchange and authentication defined by the SI Protocol.
        """
        self.allura_node.connect_to_peer(peer_node_id, peer_allograph)
        print(f"SI Protocol: Node {self.node_id} established connection with {peer_node_id}.")

    def send_sovereign_message(self, recipient_node_id: str, emotional_input: str) -> str:
        """
        Sends an EML-encoded emotional message to a recipient ALLURA node.
        This demonstrates the integration of identity, EML, and node communication.
        """
        print(f"SI Protocol: Node {self.node_id} preparing to send sovereign message to {recipient_node_id}.")
        eml_message = self.allura_node.send_eml_message(recipient_node_id, emotional_input)
        # In a real SI Protocol, this message would be encrypted and routed securely.
        return eml_message

    def receive_sovereign_message(self, sender_node_id: str, eml_message: str) -> str:
        """
        Receives and interprets an EML-encoded emotional message from a sender ALLURA node.
        """
        print(f"SI Protocol: Node {self.node_id} receiving sovereign message from {sender_node_id}.")
        interpretation = self.allura_node.receive_eml_message(sender_node_id, eml_message)
        return interpretation

    def query_legacy_system(self, api_url: str, params: dict = None, headers: dict = None) -> dict:
        """
        Uses the Tool Bridge to query an external, legacy system.
        """
        print(f"SI Protocol: Node {self.node_id} querying legacy system via Tool Bridge.")
        return self.tool_bridge.query_external_api(api_url, params, headers)

    def get_node_allograph(self) -> str:
        """
        Returns the allograph of the ALLURA node associated with this SI Protocol instance.
        """
        return self.allura_node.get_current_allograph()

# Example Usage:
if __name__ == "__main__":
    # Initialize two SI Protocol instances (representing two ALLURA nodes in the network)
    si_node1 = SIProtocol("SI-Node-1")
    si_node2 = SIProtocol("SI-Node-2")

    # Nodes establish connections
    si_node1.establish_connection(si_node2.node_id, si_node2.get_node_allograph())
    si_node2.establish_connection(si_node1.node_id, si_node1.get_node_allograph())

    # Node 1 sends an emotional message to Node 2
    eml_msg_from_1_to_2 = si_node1.send_sovereign_message("SI-Node-2", "joy")
    if eml_msg_from_1_to_2:
        si_node2.receive_sovereign_message("SI-Node-1", eml_msg_from_1_to_2)

    time.sleep(1)

    # Node 2 sends an emotional message to Node 1
    eml_msg_from_2_to_1 = si_node2.send_sovereign_message("SI-Node-1", "calm")
    if eml_msg_from_2_to_1:
        si_node1.receive_sovereign_message("SI-Node-2", eml_msg_from_2_to_1)

    # Node 1 queries a legacy system via its Tool Bridge
    print("\n--- SI Protocol Node 1 Querying Legacy System ---")
    legacy_data = si_node1.query_legacy_system("https://api.coindesk.com/v1/bpi/currentprice.json")
    if legacy_data and "bpi" in legacy_data:
        print("SI Protocol: Node 1 received Bitcoin Price Index (USD):", legacy_data["bpi"]["USD"]["rate"])
    else:
        print("SI Protocol: Node 1 failed to retrieve legacy data.")

    # Node 2 simulates DeFi interaction via its Tool Bridge
    print("\n--- SI Protocol Node 2 Simulating DeFi Interaction ---")
    defi_result = si_node2.tool_bridge.interact_with_defi_platform("SovereignLend", "borrow", 500.0, "USD")
    print("SI Protocol: Node 2 DeFi interaction result:", defi_result)
