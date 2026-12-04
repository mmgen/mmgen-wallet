import os as overlay_fake_os
from .local_orig import *

if overlay_fake_os.getenv('MMGEN_TEST_SUITE_BOGUS_UNSPENT_DATA'):

	class overlay_fake_RPCClient:

		call_orig = RPCClient.call

		async def call(self, method, *args, **kwargs):
			match method:
				case 'gettransaction':
					return {'hex': 'deadbeef'}
				case _:
					return await overlay_fake_RPCClient.call_orig(self, method, *args, **kwargs)

	RPCClient.call = overlay_fake_RPCClient.call
