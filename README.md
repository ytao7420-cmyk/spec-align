# SpecAlign

A GenLayer Intelligent Contract that settles product/API docs claims by GenLayer consensus (ALIGNED / MISALIGNED / UNCLEAR).

The stored verdict is the comparative consensus result from `gl.eq_principle.prompt_comparative` after validators fetch live https pages with `web.render` and decide with `exec_prompt`. The contract does not map claim wording or URLs to an outcome.

## Live deployment (Studionet, chain 61999)

- Contract: [`0x4C9B20Ac660dB05F53C24E353C82183A746e665d`](https://explorer-studio.genlayer.com/address/0x4C9B20Ac660dB05F53C24E353C82183A746e665d)
- Deploy transaction: [`0x533601029dd3ac04630f5263ed9a30d29986a19a66a62fc83019a56ffa2aa084`](https://explorer-studio.genlayer.com/tx/0x533601029dd3ac04630f5263ed9a30d29986a19a66a62fc83019a56ffa2aa084) — `FINALIZED`, `MAJORITY_AGREE`, leader execution `SUCCESS`
- Deployer: `0xcd1DabF73cC80EDeE8BA664c34A5d636b6e407f9`
- Contract source SHA-256: `d8efeffa072cd3a80c3da5d22a556b4ed69df93b127181b41e6622736c81c06e`
- RPC: `https://studio.genlayer.com/api`
- Explorer: https://explorer-studio.genlayer.com
- Source: https://github.com/ytao7420-cmyk/spec-align
- Public site: https://spec-align.vercel.app

Verified on-chain read-back after the consensus writes finalized:

| Case | Verdict | Consensus write | Status |
| --- | --- | --- | --- |
| `sa-1` | `ALIGNED` | [`0x0b1d0f53…`](https://explorer-studio.genlayer.com/tx/0x0b1d0f5315c76240e1ab30ae64615acf79caaf0ceb2319166040ce68ee6bba3e) | `FINALIZED` / `MAJORITY_AGREE` / leader `SUCCESS` |
| `sa-2` | `MISALIGNED` | [`0x0c05f37f…`](https://explorer-studio.genlayer.com/tx/0x0c05f37f42e5096467d45b27ecdfd4e308cfed3cc9fc14f34813f956a4797361) | `FINALIZED` / `MAJORITY_AGREE` / leader `SUCCESS` |

## Reproduce tests

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

## Disclaimer

Evidence reading of public docs only. Not a product endorsement or certification.
