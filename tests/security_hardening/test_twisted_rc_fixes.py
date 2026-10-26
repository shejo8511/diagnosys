"""Bounded regression of all six RC fixes, isolated from application imports.

The protocol probes run in short-lived subprocesses with no sockets or database.
Only this exact security harness contains the intentionally test-only mail code.
"""
import json
import subprocess
import sys

import pytest


PROBE = r'''"""Bounded, synthetic protocol probes; no sockets, application data or payload logging."""
import importlib.metadata
import inspect
import json
import re
import sys

from twisted.internet.task import Clock
from twisted.internet.testing import StringTransport


def http_headers():
    from twisted.web.http import HTTPChannel, Request
    outcomes={}
    for label,value in [('NORMAL',b'ordinary'),('BARE_LF',b'a\nb'),('BARE_CR',b'a\rb'),('NUL',b'a\x00b')]:
        dispatched=[]
        class ProbeRequest(Request):
            def process(self):
                dispatched.append(self.path)
                self.setHeader(b'content-length',b'2')
                self.write(b'OK')
                self.finish()
        channel=HTTPChannel()
        channel.requestFactory=ProbeRequest
        channel.callLater=Clock().callLater
        transport=StringTransport()
        channel.makeConnection(transport)
        request=b'GET /public HTTP/1.1\r\nHost: localhost\r\nX-Probe: '+value+b'\r\n\r\n'
        if label!='NORMAL':
            request+=b'GET /protected HTTP/1.1\r\nHost: localhost\r\n\r\n'
        channel.dataReceived(request)
        if label=='NORMAL':
            assert dispatched==[b'/public'] and transport.value().startswith(b'HTTP/1.1 200'),label
        else:
            assert dispatched==[] and transport.disconnecting and b'400' in transport.value(),label
        channel.setTimeout(None)
        outcomes[label]='PASS'
    return outcomes


def telnet_bound():
    from twisted.conch.telnet import Telnet,IAC,SB
    protocol=Telnet()
    assert protocol._MAX_SUBNEGOTIATION_LENGTH==4096
    protocol._MAX_SUBNEGOTIATION_LENGTH=16
    transport=StringTransport()
    protocol.makeConnection(transport)
    protocol.dataReceived(IAC+SB+b'\x01'+b'x'*32)
    assert transport.disconnecting
    assert len(protocol.commands)<=16
    protocol.dataReceived(b'x'*32)
    assert len(protocol.commands)<=16
    return dict(test_limit=16,buffer_bounded=True,disconnected=True)


def imap_search():
    from twisted.mail.imap4 import parseNestedParens
    for data in (b'{-1}\r\nx',b'{-100}\r\nxy'):
        try:
            parseNestedParens(data)
        except ValueError as error:
            assert str(error)=='Illegal literal size'
        else:
            raise AssertionError('NEGATIVE_LITERAL_NOT_REJECTED')
    assert parseNestedParens(b'{3}\r\nabc')==[b'abc']
    return dict(negative_literals_rejected=2,positive_control=True)


def xml_bounds():
    from twisted.words.xish.domish import ExpatElementStream,SuxElementStream,ParserError
    checked=[]
    for cls in (ExpatElementStream,SuxElementStream):
        for label in ('BYTE_CAP','ELEMENT_CAP'):
            stream=cls()
            stream.DocumentStartEvent=lambda element:None
            stream.ElementEvent=lambda element:None
            stream.DocumentEndEvent=lambda:None
            assert stream.maxStanzaSize==10*1024*1024 and stream.maxElementCount==100000
            stream.maxStanzaSize=48 if label=='BYTE_CAP' else 512
            stream.maxElementCount=4
            stream.parse(b'<stream>')
            try:
                if label=='BYTE_CAP':
                    stream.parse(b'<container>')
                    for _ in range(4):
                        stream.parse(b'x'*16)
                else:
                    for _ in range(6):
                        stream.parse(b'<a>')
            except ParserError:
                pass
            else:
                raise AssertionError(label+'_NOT_ENFORCED')
            checked.append(cls.__name__+':'+label)
    return dict(checks=checked,large_allocations=False)


def irc_bound():
    from twisted.words.protocols.irc import IRC
    protocol=IRC()
    assert protocol.MAX_LENGTH==16384
    protocol.MAX_LENGTH=16
    transport=StringTransport()
    protocol.makeConnection(transport)
    protocol.dataReceived(b'x'*17)
    assert transport.disconnecting and protocol.buffer==''
    return dict(test_limit=16,buffer_cleared=True,disconnected=True)


def imap_redos():
    from twisted.mail.imap4 import wildcardToRegexp
    source=inspect.getsource(wildcardToRegexp)
    assert 're.split' in source and 're.escape' in source
    for literal in ('(a+)+z','[a-z]+','a.b','a|b','a{2}','^x$'):
        pattern=wildcardToRegexp(literal,'/')
        assert pattern.fullmatch(literal)
        assert pattern.pattern==re.escape(literal)
    pattern=wildcardToRegexp('(a+)+z','/')
    assert pattern.fullmatch('a'*256+'!') is None
    assert wildcardToRegexp('folder/*','/').fullmatch('folder/a/b')
    assert wildcardToRegexp('folder/%','/').fullmatch('folder/a')
    assert wildcardToRegexp('folder/%','/').fullmatch('folder/a/b') is None
    return dict(regex_metacharacters_literal=True,imap_wildcards_preserved=True,bounded_input=257)


if __name__=='__main__':
    assert importlib.metadata.version('Twisted')=='26.10.0rc1'
    tests={'http':http_headers,'telnet':telnet_bound,'imap_search':imap_search,'xml':xml_bounds,'irc':irc_bound,'imap_redos':imap_redos}
    label=sys.argv[1]
    try:
        result=tests[label]()
    except Exception as error:
        # Never print protocol data, only safe classification labels.
        print(json.dumps(dict(test=label,status='FAIL',error_type=type(error).__name__)))
        sys.exit(1)
    print(json.dumps(dict(test=label,status='PASS',result=result)))
'''


@pytest.mark.parametrize("label", ["http", "telnet", "imap_search", "xml", "irc", "imap_redos"])
def test_exact_twisted_rc_security_fix(label):
    result = subprocess.run(
        [sys.executable, "-B", "-c", PROBE, label],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 0, f"BOUNDED_FIX_FAILED:{label}"
    receipt = json.loads(result.stdout)
    assert receipt["test"] == label and receipt["status"] == "PASS"
