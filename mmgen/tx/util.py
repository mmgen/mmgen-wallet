# MMGen Wallet, a terminal-based cryptocurrency wallet
# Copyright (C)2013-2026 The MMGen Project <mmgen@tuta.io>
# Licensed under the GNU General Public License, Version 3:
#   https://www.gnu.org/licenses
# Public project repositories:
#   https://github.com/mmgen/mmgen-wallet
#   https://gitlab.com/mmgen/mmgen-wallet

"""
tx.util: transaction-related utilities
"""

from ..util import die

def check_fee(proto, fee):
	if fee and fee > proto.max_tx_fee:
		die('MaxFeeExceeded', fee_too_high_msg(proto, fee))

def fee_too_high_msg(proto, fee, *, desc='transaction'):
	return '{a} {c}: {d} fee too high! (> {b} {c})'.format(
		a = fee.hl(color=None),
		b = proto.max_tx_fee,
		c = proto.dcoin,
		d = desc)
