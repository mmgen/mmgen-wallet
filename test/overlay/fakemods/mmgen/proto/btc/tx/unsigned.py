import os as overlay_fake_os
from .unsigned_orig import *

if overlay_fake_os.getenv('MMGEN_TEST_SUITE_LEGACY_TX'):

	class overlay_fake_Unsigned:

		async def check_input_txs_attr(self):
			pass

		async def check_input_prevout(self, d):
			pass

	Unsigned.check_input_txs_attr = overlay_fake_Unsigned.check_input_txs_attr
	Unsigned.check_input_prevout = overlay_fake_Unsigned.check_input_prevout

elif overlay_fake_os.getenv('MMGEN_TEST_SUITE_BOGUS_UNSPENT_DATA'):

	class overlay_fake_Unsigned:

		async def check_input_prevout(self, d):
			if not d.txid in self.input_txs:
				die('TxIntegrityCheckError', f'data missing for input transaction {d.txid}')

	Unsigned.check_input_prevout = overlay_fake_Unsigned.check_input_prevout
