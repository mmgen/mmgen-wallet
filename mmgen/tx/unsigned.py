# MMGen Wallet, a terminal-based cryptocurrency wallet
# Copyright (C)2013-2026 The MMGen Project <mmgen@tuta.io>
# Licensed under the GNU General Public License, Version 3:
#   https://www.gnu.org/licenses
# Public project repositories:
#   https://github.com/mmgen/mmgen-wallet
#   https://gitlab.com/mmgen/mmgen-wallet

"""
tx.unsigned: unsigned transaction class
"""

from ..util import remove_dups
from .completed import Completed

class Unsigned(Completed):
	desc = 'unsigned transaction'
	ext  = 'rawtx'
	automount = False

	async def sign(self, keys, *, tx_num_str=''):
		from .util import check_fee
		check_fee(self.proto, self.fee)
		self.check_correct_chain()
		return await self.proto_sign(keys, tx_num_str=tx_num_str)

	def delete_attrs(self, desc, attr):
		for e in getattr(self, desc):
			if hasattr(e, attr):
				delattr(e, attr)

	def get_sids(self, desc):
		return remove_dups(
			(e.mmid.sid for e in getattr(self, desc) if e.mmid),
			quiet = True)

class AutomountUnsigned(Unsigned):
	desc = 'unsigned automount transaction'
	ext  = 'arawtx'
	automount = True
