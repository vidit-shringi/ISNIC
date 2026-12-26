from unittest import TestCase
from validate import check

class Checks(TestCase):
    def test_hosts(self):
        for host in ["demo.pages.dev","demo.netlify.app","demo.vercel.app","demo.github.io"]:
            check("my-lab",dict(owner="demo",target=host))

    def test_invalid(self):
        for name,owner,host in [
            ("admin","abc","x.pages.dev"),("a.b","abc","x.pages.dev"),
            ("lab","a--b","x.pages.dev"),("lab","abc","127.0.0.1"),
            ("lab","abc","fakepages.dev"),("lab","abc","x.pages.dev.other"),
            ("lab","abc","https://x.pages.dev"),("lab","abc","pages.dev")]:
            with self.subTest(name=name,owner=owner,host=host), self.assertRaises(ValueError):
                check(name,dict(owner=owner,target=host))
