"""
Project: BORDER-SHIELD-X | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.tunnel_deterrence import SubsurfaceAndDeescalationCore
from modules.biometric_vault import BorderCheckpostSecurity

if __name__ == "__main__":
    sub = SubsurfaceAndDeescalationCore()
    sec = BorderCheckpostSecurity()
    print("GPR TUNNEL:", sub.scan_gpr_tunnel(24.2, 4.5))
    print("DE-ESCALATION:", sub.trigger_non_lethal_deterrence(18.0))
    print("CONVOY SAFE:", sub.check_patrol_convoy_route(0.82))
    print("BIOMETRIC:", sec.verify_offline_biometric(0.92, 0.89))
    print("VAULT:", sec.seal_quantum_evidence_ledger("SEIZURE_ID_904: 50000 YABA PILLS"))
