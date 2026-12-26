"""Local-only .internshield demonstration. No forwarding, no public DNS changes."""
from dnslib import A, QTYPE, RCODE, RR
from dnslib.server import BaseResolver, DNSServer

NAMES = {"lab.internshield.", "demo.internshield."}

class Local(BaseResolver):
    def resolve(self, request, handler):
        reply = request.reply(ra=0)
        name = str(request.q.qname).lower()
        if not name.endswith(".internshield."):
            reply.header.rcode = RCODE.REFUSED
        elif name not in NAMES:
            reply.header.rcode = RCODE.NXDOMAIN
        elif request.q.qtype == QTYPE.A:
            reply.add_answer(RR(request.q.qname, QTYPE.A, ttl=30, rdata=A("127.0.0.1")))
        return reply

if __name__ == "__main__":
    DNSServer(Local(), address="127.0.0.1", port=53535).start()
