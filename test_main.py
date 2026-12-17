import unittest,json
from main import csv_ke_json
class T(unittest.TestCase):
    def test_konversi(self):
        hasil=json.loads(csv_ke_json("nama,kota\nBudi,Pare")); self.assertEqual(hasil[0]["kota"],"Pare")
if __name__=="__main__": unittest.main()
