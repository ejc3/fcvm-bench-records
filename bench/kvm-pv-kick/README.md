# KVM: a pending PV kick lost to an async page-ready completion

Raw results behind the two patches sent to kvm@vger.kernel.org on 2026-12-31:
[the fix](https://marc.info/?l=kvm&m=179875066118498&w=2) and
[its selftest](https://marc.info/?l=kvm&m=179875067818507&w=2).
`fix` is the kernel with the fix, `nofix` the same kernel without it.

| | without the fix | with it |
|---|---|---|
| guests hung, of 900 restored (Intel) | 26 | 0 |
| the new selftest, 10 runs (Intel and AMD, each) | 10 fail | 10 pass |
| 114 other KVM selftests | same results | same results |
| KVM-unit-tests, 88 | same results | same results |

- `intel-8259cl/`: Xeon Platinum 8259CL, bare metal, 7.4.0-rc5 (the kernel the patches apply to).
  `guests.txt` has the totals, `arms.txt` the order in which the two kernels' KVM modules were loaded.
- `amd-9r45/`: EPYC 9R45, bare metal, Ubuntu's 7.0.0-1021-aws, with an earlier version of the patches.
- `*.selftests`: each KVM selftest with its exit status (4 is a skip, 137 means
  it was killed) and time. `mmu_stress_test` ran past its 2 minutes with NUMA balancing on and held up the
  tests after it; `*.selftests.rerun` has those tests again with NUMA balancing off, which all pass.
- `*.unit.short`: KVM-unit-tests, one line per test. `*.ours`: exit status of the new selftest, 10 runs.
