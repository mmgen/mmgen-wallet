# MMGen Wallet, a terminal-based cryptocurrency wallet
# Copyright (C)2013-2026 The MMGen Project <mmgen@tuta.io>
# Licensed under the GNU General Public License, Version 3:
#   https://www.gnu.org/licenses
# Public project repositories:
#   https://github.com/mmgen/mmgen-wallet
#   https://gitlab.com/mmgen/mmgen-wallet

"""
proto.btc.tx.unsigned: Bitcoin unsigned transaction class
"""

from ....tx import unsigned as TxBase
from ....obj import CoinTxID, MMGenDict
from ....util import msg, msg_r, ymsg, suf, die

from .base import decodeScriptPubKey
from .completed import Completed

def do_addr_mismatch_err(d, ds, i):
	if ds.addr_fmt != d.addr.addr_fmt:
		msg(f'Address format of scriptPubKey ({ds.addr_fmt}) does not match that of address '
			f'({d.addr.addr_fmt}) in input #{i + 1}')
	die(3, ('ERROR: Address and scriptPubKey of transaction input #{} do not match!'
			+ ('\n  {:23}{}' * 3)).format(
		i + 1,
		'address:',               d.addr,
		'scriptPubKey:',          d.scriptPubKey,
		'scriptPubKey->address:', ds.addr))

class Unsigned(Completed, TxBase.Unsigned):
	desc = 'unsigned transaction'

	async def proto_sign(self, keys, *, tx_num_str):

		if (self.has_segwit_inputs() or self.has_segwit_outputs()) and not self.proto.cap('segwit'):
			die('TxIntegrityCheckError',
				f'TX has Segwit inputs or outputs, but {self.coin} doesn’t support Segwit!')

		self.cfg._util.qmsg(f'Passing {len(keys)} key{suf(keys)} to {self.rpc.daemon.exec_fn}')

		if self.has_segwit_inputs():
			from ....addrgen import KeyGenerator, AddrGenerator
			kg = KeyGenerator(self.cfg, self.proto, 'std')
			ag = AddrGenerator(self.cfg, self.proto, 'segwit')
			keydict = MMGenDict([(d.addr, d.sec) for d in keys])

		sig_data = [{
				'txid': d.txid,
				'vout': d.vout,
				'scriptPubKey': d.scriptPubKey,
				'amount': d.amt,
			} for d in self.inputs]

		for i, d in enumerate(self.inputs):
			ds = decodeScriptPubKey(self.proto, d.scriptPubKey)
			if d.addr != ds.addr:
				do_addr_mismatch_err(d, ds, i)
			if 'segwit' in self.proto.caps:
				match ds.type:
					case 'scripthash':
						sig_data[i]['redeemScript'] = ag.to_segwit_redeem_script(kg.gen_data(keydict[d.addr]))
					case 'pubkeyhash':
						del sig_data[i]['amount']

		msg_r(f'Signing transaction{tx_num_str}...')
		wifs = [d.sec.wif for d in keys]

		try:
			args = (
				('signrawtransaction', self.serialized, sig_data, wifs, self.proto.sighash_type),
				('signrawtransactionwithkey', self.serialized, wifs, sig_data, self.proto.sighash_type)
			)['sign_with_key' in self.rpc.caps]
			ret = await self.rpc.call(*args)
		except Exception as e:
			ymsg(self.rpc.daemon.sigfail_errmsg(e))
			raise

		self.update_serialized(ret['hex'])
		from ....tx import SignedTX
		new = SignedTX(cfg=self.cfg, data=self.__dict__, automount=self.automount)
		tx_decoded = await self.rpc.call('decoderawtransaction', ret['hex'])
		new.compare_size_and_estimated_size(tx_decoded)
		new.coin_txid = CoinTxID(self.deserialized.txid)
		if new.coin_txid != tx_decoded['txid']:
			die('BadMMGenTxID', 'txid mismatch (after signing)')
		msg('OK')
		return new

class AutomountUnsigned(TxBase.AutomountUnsigned, Unsigned):
	pass
