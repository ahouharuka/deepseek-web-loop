import unittest
from protocol import ProtocolError, initial_prompt, parse_response, result_prompt
class Tests(unittest.TestCase):
    def test_prompt(self): self.assertIn('abc',initial_prompt('task',[{'name':'tool'}],'abc'))
    def test_call(self):
        raw='```json\n{"_turn":"abc","type":"tool_call","id":"1","tool":"read","arguments":{}}\n```'; self.assertEqual(parse_response(raw,'abc')['tool'],'read')
    def test_stops(self):
        for kind in ('ask_user','final'):
            raw=f'```json\n{{"_turn":"abc","type":"{kind}","content":"hello"}}\n```'; self.assertEqual(parse_response(raw,'abc')['type'],kind)
    def test_rejects_stale(self):
        with self.assertRaises(ProtocolError): parse_response('```json\n{"_turn":"old","type":"final","content":"x"}\n```','new')
    def test_rejects_prose(self):
        with self.assertRaises(ProtocolError): parse_response('Here: ```json\n{}\n```','x')
    def test_result(self): self.assertIn('untrusted data',result_prompt({'type':'user_response','answer':'blue'},'abc'))
if __name__=='__main__': unittest.main()

