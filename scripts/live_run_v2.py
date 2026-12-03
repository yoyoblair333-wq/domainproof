#!/usr/bin/env python3
"""
Live run of the squat-proof DomainProof on GenLayer studionet.

Shows on chain that unverified claims cannot exhaust admission:

  phaseA  deploy; 16 wallets that do NOT control the site each call request_challenge(DOMAIN);
          then the site's real operator asks for a challenge (the old contract refused here)
  --      publish the operator's line at https://DOMAIN/.well-known/genlayer-proof.txt
  phaseB  operator verify() -> VERIFIED; the 16 squatters try verify() -> LINE_MISSING (two shown),
          then all 16 revoke(); a SECOND operator wallet asks for a challenge afterwards
  --      publish the second line too
  phaseC  second operator verify() -> VERIFIED; final views

Every transaction and read is recorded in docs/live/v2_run.json. Resumable.
Uses genlayer-py >= 0.19 (it attaches transaction fees). Keys are generated on
first run in docs/live/.keys.json (git-ignored).
"""

import json
import os
import sys
from datetime import datetime, timezone

from eth_account import Account
from genlayer_py import create_account, create_client
from genlayer_py.chains import studionet

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.join(ROOT, "docs", "live", "v2_run.json")
KEYS = os.path.join(ROOT, "docs", "live", ".keys.json")
SRC = open(os.path.join(ROOT, "contracts", "domain_proof.py")).read()
DOMAIN = os.environ.get("DOMAINPROOF_DOMAIN", "yoyoblair333-wq.github.io")
SQUATTERS = 16


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Run:
    def __init__(self):
        self.d = json.load(open(RUN)) if os.path.exists(RUN) else {"network": "studionet", "domain": DOMAIN,
                                                                    "steps": [], "reads": [], "roles": {}}
        self.keys = json.load(open(KEYS)) if os.path.exists(KEYS) else {}
        self.clients = {}

    def save(self):
        json.dump(self.d, open(RUN, "w"), indent=1)

    def client(self, role):
        if role not in self.clients:
            if role not in self.keys:
                self.keys[role] = Account.create().key.hex()
                json.dump(self.keys, open(KEYS, "w"))
            acct = create_account(self.keys[role])
            c = create_client(chain=studionet, account=acct)
            if role not in self.d["roles"]:
                try:
                    c.fund_account(acct.address, 10 ** 20)
                except Exception as e:
                    print("fund", role, str(e)[:80])
                self.d["roles"][role] = acct.address
                self.save()
            self.clients[role] = c
        return self.clients[role]

    def done(self, name):
        return next((s for s in self.d["steps"] if s["name"] == name and s.get("ok")), None)

    def _record(self, name, role, h, r, extra):
        r = dict(r)
        step = {"name": name, "role": role, "from": self.d["roles"][role],
                "tx": h if isinstance(h, str) else h.hex(), "at": now(),
                "result": str(r.get("result_name") or r.get("result"))}
        leader = (r.get("consensus_data") or {}).get("leader_receipt")
        leader = leader[0] if isinstance(leader, list) and leader else leader
        if isinstance(leader, dict):
            step["execution"] = str(leader.get("execution_result"))
        step["ok"] = step.get("execution") == "SUCCESS"
        step.update(extra)
        self.d["steps"] = [s for s in self.d["steps"] if s["name"] != name] + [step]
        self.save()
        print(name, step["result"], step.get("execution"), flush=True)
        return step

    def deploy(self, name, role):
        s = self.done(name)
        if s:
            return s["address"]
        c = self.client(role)
        h = c.deploy_contract(code=SRC, args=[], fees=c.estimate_transaction_fees())
        r = c.wait_for_transaction_receipt(transaction_hash=h, wait_until="decided", interval=5000, retries=90)
        addr = (r.get("data") or {}).get("contract_address") or r.get("recipient") or r.get("to_address")
        self._record(name, role, h, r, {"address": addr})
        return addr

    def write(self, name, role, address, fn, args, expect_revert=False):
        s = self.done(name) or (expect_revert and next((x for x in self.d["steps"] if x["name"] == name), None))
        if s:
            return s
        c = self.client(role)
        h = c.write_contract(address=address, function_name=fn, args=args, fees=c.estimate_transaction_fees())
        r = c.wait_for_transaction_receipt(transaction_hash=h, wait_until="decided", interval=5000, retries=90)
        return self._record(name, role, h, r, {"contract": address, "method": fn, "args": args})

    def read(self, name, address, fn, args=None, role="operator"):
        v = self.client(role).read_contract(address=address, function_name=fn, args=args or [])
        v = json.loads(json.dumps(v, default=str))
        self.d["reads"] = [x for x in self.d["reads"] if x["name"] != name] + [
            {"name": name, "at": now(), "method": fn, "args": args or [], "value": v}]
        self.save()
        print("read", name, json.dumps(v)[:400], flush=True)
        return v


def phaseA(run):
    dp = run.deploy("deploy_domain_proof", "operator")
    run.read("config", dp, "get_config")
    for i in range(1, SQUATTERS + 1):
        run.write(f"squatter_{i:02d}_request_challenge", f"squatter_{i:02d}", dp, "request_challenge", [DOMAIN])
    run.read("config_after_16_unverified_claims", dp, "get_config")
    run.write("operator_request_challenge_after_16_unverified", "operator", dp, "request_challenge", [DOMAIN])
    p = run.read("operator_proof_pending", dp, "get_proof", [DOMAIN, run.d["roles"]["operator"]])
    print("PUBLISH:", p["challenge_line"])


def phaseB(run):
    dp = run.done("deploy_domain_proof")["address"]
    run.write("operator_verify", "operator", dp, "verify", [DOMAIN])
    run.read("operator_proof_verified", dp, "get_proof", [DOMAIN, run.d["roles"]["operator"]])
    run.read("operator_is_verified", dp, "is_verified", [DOMAIN, run.d["roles"]["operator"]])
    for i in (1, 2):
        run.write(f"squatter_{i:02d}_verify_line_missing", f"squatter_{i:02d}", dp, "verify", [DOMAIN])
        run.read(f"squatter_{i:02d}_proof_after_verify", dp, "get_proof", [DOMAIN, run.d["roles"][f"squatter_{i:02d}"]])
    run.read("verified_addresses_with_squatters_pending", dp, "verified_addresses", [DOMAIN])
    for i in range(1, SQUATTERS + 1):
        run.write(f"squatter_{i:02d}_revoke", f"squatter_{i:02d}", dp, "revoke", [DOMAIN])
    run.write("operator2_request_challenge_after_revokes", "operator2", dp, "request_challenge", [DOMAIN])
    p = run.read("operator2_proof_pending", dp, "get_proof", [DOMAIN, run.d["roles"]["operator2"]])
    print("PUBLISH:", p["challenge_line"])


def phaseC(run):
    dp = run.done("deploy_domain_proof")["address"]
    run.write("operator2_verify", "operator2", dp, "verify", [DOMAIN])
    run.read("operator2_proof_verified", dp, "get_proof", [DOMAIN, run.d["roles"]["operator2"]])
    run.read("verified_addresses_final", dp, "verified_addresses", [DOMAIN])
    run.read("config_final", dp, "get_config")
    run.d["finished_at"] = now()
    run.save()


if __name__ == "__main__":
    {"phaseA": phaseA, "phaseB": phaseB, "phaseC": phaseC}[sys.argv[1]](Run())
