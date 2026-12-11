import tempfile,unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from storage import Repository
from models import StudentVoucherPolicy, ValidationError
class StudentVoucherTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.db=Repository(Path(self.tmp.name)/'s.sqlite3')
  self.user=self.db.create_member('Student One','student001','SecureDemo123')
  self.acc=self.db.member_login('student001','SecureDemo123')
 def tearDown(self):self.tmp.cleanup()
 def order(self,code,sid=None):
  p={'lines':[{'id':1,'qty':2}],'payment':'demo_card','member_id':self.user['id'],'voucher_code':code}
  if sid is not None:p['student_id']=sid
  return self.db.place_order(p)
 def test_policy_validation(self):
  self.assertEqual(StudentVoucherPolicy.normalise(' ab12345 '),'AB12345')
  for bad in ['','   ',None,'ab1','bad id!']:
   with self.assertRaises(ValidationError):StudentVoucherPolicy.normalise(bad)
 def test_cannot_claim_without_student_id(self):
  with self.assertRaises(ValidationError):self.db.claim_student_voucher(self.acc)
 def test_claim_after_student_id(self):
  self.db.set_student_id(self.acc,'ab12345')
  v=self.db.claim_student_voucher(self.acc)
  self.assertEqual(v['value_sen'],500);self.assertTrue(v['code'].startswith('STUD-'))
  with self.assertRaises(ValidationError):self.db.claim_student_voucher(self.acc)
 def test_checkout_requires_matching_student_id(self):
  self.db.set_student_id(self.acc,'AB12345');code=self.db.claim_student_voucher(self.acc)['code']
  with self.assertRaises(ValidationError):self.order(code)
  with self.assertRaises(ValidationError):self.order(code,'ZZ99999')
  o=self.order(code,'ab12345');self.assertGreaterEqual(o['discount_sen'],500)
  with self.assertRaises(ValidationError):self.order(code,'AB12345')
 def test_student_id_unique(self):
  self.db.set_student_id(self.acc,'AB12345')
  with self.assertRaises(ValidationError):self.db.create_member('Two','student002','SecureDemo123','ab12345')
 def test_register_with_student_id(self):
  m=self.db.create_member('Two','student002','SecureDemo123','cd67890')
  self.assertEqual(self.db.member(m['id'])['student_id'],'CD67890')
if __name__=='__main__':unittest.main()
