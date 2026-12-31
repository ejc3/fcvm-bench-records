== selftests.short: 115 with the fix, 115 without; differences (< without, > with):
72c72
< x86/pv_kick_async_pf_test exit=254
---
> x86/pv_kick_async_pf_test exit=0
== unit.short: 88 with the fix, 88 without; differences (< without, > with):
none
== by result, with the fix
     75 exit=0
      2 exit=1
     11 exit=254
     27 exit=4
     58 PASS
     30 SKIP
== nofix
pv_kick_async_pf_test runs, exit: 10 254
== fix
pv_kick_async_pf_test runs, exit: 10 0
