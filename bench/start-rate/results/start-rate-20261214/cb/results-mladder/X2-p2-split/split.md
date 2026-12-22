window 20 s, 13994 clones healthy in it (699.7/s), 13999 spawned; 328992 samples at 99 Hz, 215131 not idle = 108.7 cores sampled busy; hoststat: {'span_s': 19.9, 'busy_cores': 126.7, 'guest_share_of_busy': 0.148, 'system_share_of_busy': 0.7}
CPU per start, all processes: 155.28 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 62.611 | 0.4032 | 0.676 | 0.324 | 0.0 |
| :# | 33.179 | 0.2137 | 1.0 | 0.0 | 0.0 |
| fcvm-netns | 12.669 | 0.0816 | 0.764 | 0.236 | 0.0 |
| pasta-849981eb# | 11.488 | 0.074 | 0.965 | 0.035 | 0.0 |
| tokio-rt-worker | 9.373 | 0.0604 | 0.762 | 0.238 | 0.0 |
| firecracker other threads | 8.817 | 0.0568 | 0.907 | 0.093 | 0.0 |
| python# | 4.233 | 0.0273 | 0.799 | 0.201 | 0.0 |
| :-# | 2.891 | 0.0186 | 1.0 | 0.0 | 0.0 |
| swapper (interrupts on idle CPUs) | 2.207 | 0.0142 | 0.999 | 0.001 | 0.0 |
| fc_q0_rootfs | 1.239 | 0.008 | 0.827 | 0.173 | 0.0 |
| ps | 1.03 | 0.0066 | 0.744 | 0.256 | 0.0 |
| firecracker vCPU threads | 0.909 | 0.0059 | 0.801 | 0.199 | 0.0 |
| pgrep | 0.8 | 0.0052 | 0.801 | 0.199 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.749 | 0.0048 | 1.0 | 0.0 | 0.0 |
| (udev-worker) | 0.555 | 0.0036 | 0.657 | 0.343 | 0.0 |
| kworker: delayed_vfree_work | 0.375 | 0.0024 | 1.0 | 0.0 | 0.0 |
| fc_api | 0.322 | 0.0021 | 0.666 | 0.334 | 0.0 |
| kworker: (no work function) | 0.235 | 0.0015 | 0.991 | 0.009 | 0.0 |
| kworker: [unknown] | 0.204 | 0.0013 | 0.865 | 0.135 | 0.0 |
| kworker: process_srcu | 0.158 | 0.001 | 1.0 | 0.0 | 0.0 |
| kworker: mmput_async_fn | 0.123 | 0.0008 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.11 | 0.0007 | 0.533 | 0.467 | 0.0 |
| kworker: simple_end_io_work | 0.107 | 0.0007 | 1.0 | 0.0 | 0.0 |
| ksoftirqd | 0.092 | 0.0006 | 1.0 | 0.0 | 0.0 |
| kworker: orig_write_end_io_work | 0.089 | 0.0006 | 1.0 | 0.0 | 0.0 |
| snapd | 0.087 | 0.0006 | 0.306 | 0.694 | 0.0 |
| fc_numa_window | 0.06 | 0.0004 | 0.904 | 0.096 | 0.0 |
| bpftrace | 0.052 | 0.0003 | 0.625 | 0.375 | 0.0 |
| kworker: mld_ifc_work | 0.046 | 0.0003 | 0.906 | 0.094 | 0.0 |
| kworker: irqfd_shutdown | 0.042 | 0.0003 | 1.0 | 0.0 | 0.0 |
| landscape-sysin | 0.03 | 0.0002 | 0.512 | 0.488 | 0.0 |
| bash | 0.027 | 0.0002 | 0.973 | 0.027 | 0.0 |
| awk | 0.026 | 0.0002 | 0.167 | 0.833 | 0.0 |
| btrfs | 0.025 | 0.0002 | 0.4 | 0.6 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.025 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.023 | 0.0001 | 1.0 | 0.0 | 0.0 |
| perf | 0.023 | 0.0001 | 0.906 | 0.094 | 0.0 |
| systemd | 0.022 | 0.0001 | 0.419 | 0.581 | 0.0 |
| kworker: drain_vmap_area_work | 0.02 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.018 | 0.0001 | 1.0 | 0.0 | 0.0 |
| ssm-document-wo | 0.018 | 0.0001 | 1.0 | 0.0 | 0.0 |
| rsync | 0.018 | 0.0001 | 0.4 | 0.6 | 0.0 |
| kthreadd | 0.017 | 0.0001 | 1.0 | 0.0 | 0.0 |
| sshd | 0.017 | 0.0001 | 0.435 | 0.565 | 0.0 |
| kworker: kfree_rcu_work | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wb_workfn | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.012 | 0.0001 | 0.375 | 0.625 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.008 | 0.0001 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| amazon-ssm-agen | 0.006 | 0.0 | 0.375 | 0.625 | 0.0 |
| grep | 0.004 | 0.0 | 0.6 | 0.4 | 0.0 |
| kworker: ext4_end_io_rsv_work | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| dbus-daemon | 0.003 | 0.0 | 0.25 | 0.75 | 0.0 |
| cat | 0.002 | 0.0 | 0.667 | 0.333 | 0.0 |
| sed | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| (sd-exec-strv) | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| (direxec) | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: __free_bus | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| irqbalance | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| head | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_work_helper | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| ssm-agent-worke | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sh | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| podman-system-g | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-debug-g | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-fstab-g | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| cloud-init-gene | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-sysv-ge | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-rc-loca | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| systemctl | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| run-parts | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 00-header | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| release-upgrade | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_init | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_fput | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: do_cache_clean | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: lru_add_drain_per_cpu | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_unlock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| base# | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| netplan | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sshd-socket-gen | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-integri | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-system- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: pci_pme_list_scan | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-logind | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: bpf_prog_free_images | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-veritys | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sleep | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wakeme_after_rcu | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: blk_mq_run_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: round_jiffies_up | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_lock_irq | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| expr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| tr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| update-motd-fsc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khungtaskd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: psi_avgs_work | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 86742 samples

top 25 kernel symbols (inclusive samples):
    58458  el0t_64_sync_handler
    58458  el0t_64_sync
    54813  el0_svc
    53934  do_el0_svc
    53887  el0_svc_common.constprop.0
    50889  invoke_syscall
    36184  __arm64_sys_ioctl
    34907  userfaultfd_ioctl
    33089  mfill_atomic_copy
    29294  __mfill_atomic_pte
    18402  mfill_atomic_install_pte
    16388  _raw_spin_unlock_irqrestore
    15062  folio_add_lru_vma
    14846  folio_add_lru
    14825  __folio_batch_add_and_move
     6989  anon_alloc_folio
     6466  alloc_pages_mpol
     6417  vma_alloc_folio_noprof
     6406  __alloc_frozen_pages_noprof
     6355  folio_alloc_mpol_noprof
     5520  _raw_write_unlock_irq
     5049  get_page_from_freelist
     4837  kernel_clone
     4014  queued_spin_lock_slowpath
     3803  __arch_copy_from_user
top 25 user symbols (inclusive samples):
    86253  [unknown]
    39073  ioctl
    17780  __libc_start_main
     3240  pthread_create
     2151  __libc_fork
     1934  wait4
     1786  __poll
     1750  _Fork
     1387  preadv64v2
      798  syscall
      720  __setpgid
      674  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
      594  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
      586  malloc
      495  read
      442  open64
      408  realloc
      339  cfree
      331  statx
      327  posix_fadvise
      293  execve
      258  _dl_catch_exception
      255  write
      232  __close
      208  prctl

## :#: 45966 samples

top 25 kernel symbols (inclusive samples):
    45965  el0t_64_sync_handler
    45965  el0t_64_sync
    45965  el0_svc
    35209  do_group_exit
    30622  exit_to_user_mode_loop
    30622  get_signal
    30622  arch_do_signal_or_restart
    30489  do_exit
    27495  mmput
    27490  __mmput
    27487  exit_mmap
    20494  unmap_vmas
    20439  __zap_vma_range
    18662  __tlb_batch_free_encoded_pages
    18652  free_pages_and_swap_cache
    17888  _raw_spin_unlock_irqrestore
    17594  tlb_flush_mmu
    15467  _raw_write_unlock_irq
    15343  el0_svc_common.constprop.0
    15343  do_el0_svc
    15343  invoke_syscall
    10756  __arm64_sys_exit
     8902  folios_put_refs
     5698  __mmu_notifier_release
     5692  kvm_arch_flush_shadow_all
top 25 user symbols (inclusive samples):
       83  [unknown]
        1  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        1  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        1  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        1  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        1  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        1  syscall
        1  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  <std::sys::thread::unix::Thread>::new::thread_start

## fcvm-netns: 17552 samples

top 25 kernel symbols (inclusive samples):
    17350  el0t_64_sync_handler
    17350  el0t_64_sync
    17340  el0_svc
    17322  do_el0_svc
    17320  el0_svc_common.constprop.0
    17306  invoke_syscall
    16483  __sock_sendmsg
    16475  __arm64_sys_sendto
    16472  __sys_sendto
    16450  netlink_sendmsg
    16435  netlink_unicast
    16415  netlink_rcv_skb
    16365  netlink_dump
    15886  __netlink_dump_start
    14950  sock_diag_rcv
    14948  sock_diag_rcv_msg
     7152  inet_diag_handler_cmd
     7147  inet_diag_dump
     7147  __inet_diag_dump
     6876  __pi_memset_generic
     3464  tcp_diag_dump
     1463  rtnetlink_rcv
     1459  rtnetlink_rcv_msg
     1247  mutex_lock
     1242  __mutex_lock_slowpath
top 25 user symbols (inclusive samples):
    17552  [unknown]
    17552  __libc_start_main
    16485  __send
      518  recv
       83  __poll
       59  __socket
       49  __close
       47  recvmsg
       42  cfree
       41  read
       33  __default_morecore
       33  brk
       33  __sbrk
       27  open64
       23  __libc_calloc
       22  malloc
       20  realloc
       17  bpf_prog_9d46108b05f05252_tracepoint_lock_contention_end
       13  sendmsg
        6  bpf_prog_2b04e83e2531515d_tracepoint_lock_contention_begin
        6  ioctl
        6  setsockopt
        3  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
        3  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
        2  memcmp

## pasta-849981eb#: 15916 samples

top 25 kernel symbols (inclusive samples):
    15342  el0t_64_sync_handler
    15342  el0t_64_sync
    15335  el0_svc
    15248  el0_svc_common.constprop.0
    15248  do_el0_svc
    15172  invoke_syscall
    11294  _raw_write_unlock_irq
    10798  __arm64_sys_clone
    10798  __do_sys_clone
    10796  kernel_clone
     3412  __arm64_sys_waitid
     3410  kernel_waitid
     3409  __do_sys_waitid
     3408  do_wait
     3403  __do_wait
     2401  _raw_read_lock
     2399  queued_read_lock_slowpath
     2388  queued_spin_lock_slowpath
     1001  wait_consider_task
      290  copy_process
      278  __arm64_sys_epoll_pwait
      270  do_epoll_pwait.part.0
      265  _raw_spin_unlock_irqrestore
      254  do_epoll_wait
      249  call_on_irq_stack
top 25 user symbols (inclusive samples):
    15907  [unknown]
    15799  _start
    15799  __libc_start_main
    15759  main
    10854  __clone
     3426  pasta_child_handler
     3421  __kernel_rt_sigreturn
     3416  waitid
     1507  fwd_listen_sync
      353  epoll_pwait
      227  udp_tap_handler
      205  pasta_netns_quit_timer_handler
      177  tap_handler
      171  tap4_handler.part.0.isra.0
      150  udp_flow_new
      149  tap6_handler.part.0.isra.0
      141  openat64
      122  writev
      122  tap_send_frames
      121  read
       87  flowside_sock_l4
       80  sock_l4_
       79  tap_handler_pasta
       74  flow_defer_handler
       65  fwd_listen_sync_

## tokio-rt-worker: 12985 samples

top 25 kernel symbols (inclusive samples):
    11065  el0t_64_sync_handler
    11065  el0t_64_sync
    10175  el0_svc
     9900  do_el0_svc
     9895  el0_svc_common.constprop.0
     9644  invoke_syscall
     2993  __arm64_sys_ioctl
     2860  __arm64_sys_unlinkat
     2667  filename_unlinkat
     1917  iput
     1915  iput.part.0
     1909  evict
     1410  btrfs_ioctl_snap_create_v2
     1409  btrfs_ioctl
     1409  btrfs_mksnapshot
     1407  btrfs_mksubvol
     1407  __btrfs_ioctl_snap_create
     1373  btrfs_commit_transaction
     1320  _raw_spin_lock
     1025  _raw_spin_unlock_irqrestore
     1023  filemap_fdatawrite_range
     1023  filemap_writeback
     1021  do_writepages
      936  btrfs_search_slot
      861  do_mem_abort
top 25 user symbols (inclusive samples):
    12985  [unknown]
     3023  ioctl
     2862  unlinkat
      790  epoll_pwait
      548  syscall
      456  rename
      369  pthread_create
      254  open64
      230  cfree
      202  write
      196  __close
      173  __munmap
      147  statx
      134  __madvise
      115  malloc
      114  mkdir
      108  epoll_ctl
      100  accept4
       95  recv
       73  unlink
       68  __mmap
       67  read
       66  connect
       63  readdir64
       63  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## firecracker other threads: 12215 samples

top 25 kernel symbols (inclusive samples):
    11060  el0t_64_sync_handler
    11060  el0t_64_sync
     8385  el0_svc
     8204  do_el0_svc
     8199  el0_svc_common.constprop.0
     7700  invoke_syscall
     2634  do_mem_abort
     2626  do_page_fault
     2519  handle_mm_fault
     2513  el0_da
     2489  __handle_mm_fault
     2486  __arm64_sys_clone3
     2486  __do_sys_clone3
     2483  kernel_clone
     2272  _raw_write_unlock_irq
     1887  do_wp_page
     1641  ptep_clear_flush
     1068  __arm64_sys_seccomp
     1063  do_seccomp
     1061  bpf_prog_create_from_user
     1039  bpf_prepare_filter
     1035  bpf_prog_select_runtime
     1034  __bpf_prog_select_runtime
     1033  bpf_int_jit_compile
      971  __arm64_sys_ioctl
top 25 user symbols (inclusive samples):
    11725  [unknown]
    10668  _start
    10658  __libc_start_main
    10637  main
    10552  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    10532  firecracker::main
     8631  firecracker::api_server_adapter::run_with_api
     6224  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     5335  vmm::builder::build_microvm_from_snapshot
     2619  <std::sys::thread::unix::Thread>::new
     2605  pthread_create
     2126  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     1872  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     1457  ioctl
     1123  syscall
     1093  vmm::seccomp::apply_filter_to_process
     1063  vmm::vstate::memory::defer_numa_balancing
      803  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      744  <vmm::arch::aarch64::vm::KvmVm>::start_vcpus
      639  firecracker::resize_fdtable
      638  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      635  __dup2
      521  <vmm::devices::virtio::net::device::Net>::process_tx
      517  <vmm::devices::virtio::block::virtio::device::VirtioBlock>::spawn_worker
      475  execve

## python#: 5864 samples

top 25 kernel symbols (inclusive samples):
     4678  el0t_64_sync_handler
     4678  el0t_64_sync
     4665  el0_svc
     4635  do_el0_svc
     4633  el0_svc_common.constprop.0
     4601  invoke_syscall
     2024  _raw_write_unlock_irq
     1798  kernel_wait4
     1798  __arm64_sys_wait4
     1798  __do_sys_wait4
     1793  do_wait
     1792  __do_wait
     1591  _raw_read_lock
     1590  queued_spin_lock_slowpath
     1590  queued_read_lock_slowpath
     1545  __arm64_sys_clone
     1544  __do_sys_clone
     1543  kernel_clone
      527  __arm64_sys_setsid
      202  wait_consider_task
      174  __arm64_sys_execve
      173  do_execveat_common.isra.0
      147  __arm64_sys_close_range
      147  filp_close
      129  sched_autogroup_create_attach
top 25 user symbols (inclusive samples):
     5862  [unknown]
     5858  _PyEval_EvalFrameDefault
     2757  _PyObject_MakeTpCall
     2647  _PyObject_Call_Prepend
     1800  wait4
     1552  __vfork
      721  Py_BytesMain
      719  PyEval_EvalCode
      718  Py_RunMain
      717  _PyRun_AnyFileObject
      717  _PyRun_SimpleFileObject
      568  _start
      568  __libc_start_main
      528  setsid
      175  execve
      155  close_range
      143  epoll_pwait
      109  PyObject_VectorcallMethod
       99  PyObject_Malloc
       96  _PyObject_CallFunction_SizeT
       81  PyObject_Vectorcall
       79  PyObject_CallOneArg
       79  write
       79  _Py_write
       72  _Py_read

## :-#: 4005 samples

top 25 kernel symbols (inclusive samples):
     4004  el0t_64_sync_handler
     4004  el0t_64_sync
     4004  el0_svc
     3991  do_exit
     3919  _raw_write_unlock_irq
     3282  el0_svc_common.constprop.0
     3282  do_el0_svc
     3282  invoke_syscall
     3272  __arm64_sys_exit
      732  do_group_exit
      722  exit_to_user_mode_loop
      722  arch_do_signal_or_restart
      722  get_signal
      158  call_on_irq_stack
      158  irq_exit_rcu
      158  handle_softirqs
      158  el1_interrupt
      158  el1h_64_irq_handler
      158  ____do_softirq
      158  __do_softirq
      158  __irq_exit_rcu
      158  el1h_64_irq
      158  do_softirq_own_stack
       42  release_task
       30  free_pids
top 25 user symbols (inclusive samples):

## swapper (interrupts on idle CPUs): 3058 samples

top 25 kernel symbols (inclusive samples):
     3058  cpu_startup_entry
     3050  do_idle
     3018  secondary_start_kernel
     3018  __secondary_switched
     2651  __schedule
     2649  schedule_idle
     2633  finish_task_switch.isra.0
      402  call_on_irq_stack
      402  handle_softirqs
      402  ____do_softirq
      402  __do_softirq
      402  do_softirq_own_stack
      399  irq_exit_rcu
      399  el1_interrupt
      399  el1h_64_irq_handler
      399  __irq_exit_rcu
      399  el1h_64_irq
      388  default_idle_call
      258  rcu_core_si
      253  rcu_core
      197  rcu_do_batch
       61  _raw_spin_unlock_irqrestore
       56  kmem_cache_free
       40  __primary_switched
       40  rest_init
top 25 user symbols (inclusive samples):
       14  [unknown]

## fc_q0_rootfs: 1716 samples

top 25 kernel symbols (inclusive samples):
     1550  el0t_64_sync_handler
     1550  el0t_64_sync
     1491  el0_svc
     1457  do_el0_svc
     1452  el0_svc_common.constprop.0
     1421  invoke_syscall
     1275  __arm64_sys_read
     1275  ksys_read
     1254  vfs_read
     1232  filemap_read
     1000  filemap_get_pages
      817  page_cache_sync_ra
      815  force_page_cache_ra
      798  page_cache_ra_unbounded
      604  read_pages
      583  btrfs_file_read_iter
      253  btrfs_readahead
      192  copy_page_to_iter
      191  __arch_copy_to_user
      184  do_page_fault
      184  do_mem_abort
      183  __handle_mm_fault
      183  handle_mm_fault
      160  do_wp_page
      147  submit_one_bio
top 25 user symbols (inclusive samples):
     1716  [unknown]
     1716  <std::sys::thread::unix::Thread>::new::thread_start
     1655  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     1655  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     1655  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1655  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1655  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     1654  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     1513  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     1480  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     1334  read
       76  <event_manager::epoll::EpollWrapper>::poll
       72  epoll_pwait
       43  llseek
       37  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       34  <std::sys::pal::unix::stack_overflow::Handler>::new
       34  cfree
       27  __mprotect
       26  write
       23  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       22  <vmm_sys_util::linux::eventfd::EventFd>::write
       19  <vmm_sys_util::linux::eventfd::EventFd>::read
       18  __mmap
       12  std::sys::pal::unix::stack_overflow::imp::make_handler
       11  malloc

## ps: 1427 samples

top 25 kernel symbols (inclusive samples):
     1061  el0t_64_sync_handler
     1061  el0t_64_sync
     1034  el0_svc
     1016  do_el0_svc
     1014  el0_svc_common.constprop.0
      926  invoke_syscall
      533  ksys_read
      533  __arm64_sys_read
      532  vfs_read
      428  seq_read
      427  seq_read_iter
      405  proc_single_show
      300  proc_pid_status
      239  _raw_spin_unlock_irqrestore
      217  task_mem
      209  do_sys_openat2
      208  __arm64_sys_openat
      196  do_file_open
      196  path_openat
       92  access_remote_vm
       82  proc_tgid_stat
       82  __access_remote_vm
       80  __arm64_sys_newfstatat
       80  __do_sys_newfstatat
       78  vfs_fstatat
top 25 user symbols (inclusive samples):
     1427  [unknown]
     1426  __libc_start_main
      560  read
      283  open64
       84  fstatat64
       68  __close
       59  __isoc23_sscanf
       58  __mbrtowc
       51  readdir64
       51  getdents64
       23  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       21  malloc
       20  __strdup
       16  __snprintf_chk
       16  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
        8  realloc
        6  strchr
        4  __ctype_get_mb_cur_max
        4  cfree
        3  snprintf
        3  memcmp
        3  opendir
        3  __open64_nocancel
        2  __fstat64
        2  dlopen

## firecracker vCPU threads: 1260 samples

top 25 kernel symbols (inclusive samples):
     1011  el0t_64_sync_handler
     1011  el0t_64_sync
      983  el0_svc
      918  do_el0_svc
      913  el0_svc_common.constprop.0
      657  invoke_syscall
      520  __arm64_sys_ioctl
      477  kvm_vcpu_ioctl
      458  kvm_arch_vcpu_ioctl_run
      451  __schedule
      449  finish_task_switch.isra.0
      449  schedule
      408  handle_exit
      365  kvm_handle_wfx
      365  kvm_vcpu_wfi
      365  kvm_vcpu_block
      365  kvm_vcpu_halt
      187  trace_call_bpf_faultable
      152  syscall_trace_enter
      112  perf_syscall_enter
      109  perf_call_bpf_enter
      103  syscall_trace_exit
       90  perf_syscall_exit
       88  __arm64_sys_write
       88  ksys_write
top 25 user symbols (inclusive samples):
     1260  [unknown]
     1259  <std::sys::thread::unix::Thread>::new::thread_start
     1224  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     1223  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1223  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1223  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     1223  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     1221  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
      868  ioctl
      339  <vmm::vstate::vcpu::Vcpu>::run
      124  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      114  core::ptr::drop_glue::<core::cell::BorrowRefMut>
      114  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      114  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      114  <std::io::stdio::Stdout as core::io::write::Write>::flush
      114  <core::cell::Cell<isize>>::get
      114  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      114  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      114  write
      102  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
      102  std::sys::pal::unix::cvt::<isize>
      102  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
      102  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
      102  <std::sys::fd::unix::FileDesc>::write
       64  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## pgrep: 1108 samples

top 25 kernel symbols (inclusive samples):
      884  el0t_64_sync_handler
      884  el0t_64_sync
      882  el0_svc
      859  do_el0_svc
      857  el0_svc_common.constprop.0
      794  invoke_syscall
      443  ksys_read
      443  __arm64_sys_read
      441  vfs_read
      354  seq_read
      353  seq_read_iter
      335  proc_single_show
      238  proc_pid_status
      207  __arm64_sys_openat
      206  do_sys_openat2
      187  do_file_open
      187  path_openat
      172  _raw_spin_unlock_irqrestore
      149  task_mem
       81  proc_pid_cmdline_read
       80  proc_tgid_stat
       74  access_remote_vm
       69  lookup_fast
       65  __access_remote_vm
       61  pid_revalidate
top 25 user symbols (inclusive samples):
     1108  [unknown]
     1107  __libc_start_main
      465  read
      275  open64
       73  _IO_file_fopen
       73  _IO_file_open
       65  __close
       58  fstatat64
       57  __isoc23_sscanf
       39  readdir64
       39  getdents64
       18  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       16  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
        9  strncpy
        8  __snprintf_chk
        7  strchr
        5  _IO_sputbackc
        3  snprintf
        3  cfree
        2  realloc
        2  regexec
        2  __sprintf_chk
        1  _IO_un_link
        1  strnlen
        1  strchrnul
