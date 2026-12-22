window 15 s, 10975 clones healthy in it (731.7/s), 15004 spawned; 226521 samples at 99 Hz, 202360 not idle = 136.3 cores sampled busy; hoststat: {'span_s': 14.9, 'busy_cores': 172.0, 'guest_share_of_busy': 0.191, 'system_share_of_busy': 0.599}
CPU per start, all processes: 186.25 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 77.988 | 0.4187 | 0.532 | 0.468 | 0.0 |
| :# | 37.443 | 0.201 | 1.0 | 0.0 | 0.0 |
| pasta-849981eb# | 19.359 | 0.1039 | 0.975 | 0.025 | 0.0 |
| fcvm-netns | 12.466 | 0.0669 | 0.988 | 0.012 | 0.0 |
| firecracker other threads | 11.862 | 0.0637 | 0.92 | 0.08 | 0.0 |
| tokio-rt-worker | 10.75 | 0.0577 | 0.829 | 0.171 | 0.0 |
| python# | 5.566 | 0.0299 | 0.813 | 0.187 | 0.0 |
| fc_q0_rootfs | 2.043 | 0.011 | 0.85 | 0.15 | 0.0 |
| firecracker vCPU threads | 1.458 | 0.0078 | 0.867 | 0.133 | 0.0 |
| ps | 1.184 | 0.0064 | 0.767 | 0.233 | 0.0 |
| :-# | 1.158 | 0.0062 | 1.0 | 0.0 | 0.0 |
| swapper (interrupts on idle CPUs) | 0.76 | 0.0041 | 1.0 | 0.0 | 0.0 |
| (udev-worker) | 0.584 | 0.0031 | 0.669 | 0.331 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.502 | 0.0027 | 1.0 | 0.0 | 0.0 |
| pgrep | 0.498 | 0.0027 | 0.815 | 0.185 | 0.0 |
| fc_api | 0.388 | 0.0021 | 0.694 | 0.306 | 0.0 |
| kworker: delayed_vfree_work | 0.377 | 0.002 | 1.0 | 0.0 | 0.0 |
| kworker: simple_end_io_work | 0.302 | 0.0016 | 1.0 | 0.0 | 0.0 |
| kworker: (no work function) | 0.269 | 0.0014 | 1.0 | 0.0 | 0.0 |
| kworker: process_srcu | 0.124 | 0.0007 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.118 | 0.0006 | 0.461 | 0.539 | 0.0 |
| ksoftirqd | 0.114 | 0.0006 | 1.0 | 0.0 | 0.0 |
| rsync | 0.086 | 0.0005 | 0.667 | 0.333 | 0.0 |
| snapd | 0.084 | 0.0004 | 0.176 | 0.824 | 0.0 |
| kthreadd | 0.077 | 0.0004 | 1.0 | 0.0 | 0.0 |
| sshd | 0.064 | 0.0003 | 0.536 | 0.464 | 0.0 |
| fc_numa_window | 0.055 | 0.0003 | 0.9 | 0.1 | 0.0 |
| kworker: orig_write_end_io_work | 0.054 | 0.0003 | 1.0 | 0.0 | 0.0 |
| bpftrace | 0.046 | 0.0002 | 0.34 | 0.66 | 0.0 |
| kworker: btrfs_work_helper | 0.045 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: mld_ifc_work | 0.043 | 0.0002 | 1.0 | 0.0 | 0.0 |
| btrfs | 0.035 | 0.0002 | 0.842 | 0.158 | 0.0 |
| kworker: irqfd_shutdown | 0.032 | 0.0002 | 1.0 | 0.0 | 0.0 |
| bash | 0.032 | 0.0002 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.031 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: drain_vmap_area_work | 0.03 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: mmput_async_fn | 0.026 | 0.0001 | 1.0 | 0.0 | 0.0 |
| awk | 0.025 | 0.0001 | 0.148 | 0.852 | 0.0 |
| kworker: pcpu_balance_workfn | 0.022 | 0.0001 | 1.0 | 0.0 | 0.0 |
| perf | 0.021 | 0.0001 | 0.957 | 0.043 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.018 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.013 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.011 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| sed | 0.006 | 0.0 | 0.857 | 0.143 | 0.0 |
| kworker: rht_deferred_worker | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| cat | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.005 | 0.0 | 1.0 | 0.0 | 0.0 |
| amazon-ssm-agen | 0.005 | 0.0 | 0.2 | 0.8 | 0.0 |
| rcu_exp_par_gp_ | 0.005 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.004 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| 50-motd-news | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.002 | 0.0 | 0.5 | 0.5 | 0.0 |
| kworker: vmstat_update | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| khugepaged | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| perf-exec | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_sched | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| run-parts | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 10-help-text | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 50-landscape-sy | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| bc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| id | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| findmnt | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_lock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_lock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| dbus-daemon | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: __bpf_free_used_maps | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| head | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: css_killed_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| udisksd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 84736 samples

top 25 kernel symbols (inclusive samples):
    44713  el0t_64_sync_handler
    44713  el0t_64_sync
    37784  el0_svc
    36738  do_el0_svc
    36698  el0_svc_common.constprop.0
    34292  invoke_syscall
    20899  __arm64_sys_ioctl
    20438  userfaultfd_ioctl
    19661  mfill_atomic_copy
    18352  __mfill_atomic_pte
    10671  _raw_spin_unlock_irqrestore
    10417  mfill_atomic_install_pte
     9651  folio_add_lru_vma
     9490  folio_add_lru
     9478  __folio_batch_add_and_move
     6834  do_mem_abort
     6824  do_page_fault
     6667  handle_mm_fault
     6617  __handle_mm_fault
     6385  el0_da
     5044  _raw_write_unlock_irq
     4809  kernel_clone
     4698  do_wp_page
     4683  anon_alloc_folio
     4470  ptep_clear_flush
top 25 user symbols (inclusive samples):
    83914  [unknown]
    23531  ioctl
    19319  __libc_start_main
     4202  pthread_create
     1587  __libc_fork
     1572  wait4
     1132  __poll
      794  _Fork
      793  preadv64v2
      689  malloc
      659  read
      564  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
      506  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
      443  _dl_catch_exception
      436  syscall
      418  open64
      386  realloc
      377  statx
      366  execve
      358  cfree
      330  __close
      240  flock
      232  __setpgid
      200  write
      195  rename

## :#: 40683 samples

top 25 kernel symbols (inclusive samples):
    40683  el0t_64_sync_handler
    40683  el0_svc
    40683  el0t_64_sync
    32844  do_group_exit
    30418  arch_do_signal_or_restart
    30418  get_signal
    30418  exit_to_user_mode_loop
    29777  do_exit
    27717  mmput
    27716  __mmput
    27705  exit_mmap
    22353  unmap_vmas
    22320  __zap_vma_range
    21541  __tlb_batch_free_encoded_pages
    21530  free_pages_and_swap_cache
    20843  _raw_spin_unlock_irqrestore
    20644  tlb_flush_mmu
    12561  folios_put_refs
    10903  _raw_write_unlock_irq
    10265  do_el0_svc
    10265  el0_svc_common.constprop.0
    10265  invoke_syscall
     7839  __arm64_sys_exit
     4255  __mmu_notifier_release
     4254  kvm_uninit_stage2_mmu
top 25 user symbols (inclusive samples):
       75  [unknown]
        6  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        6  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        6  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        6  <std::sys::thread::unix::Thread>::new::thread_start
        6  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        3  epoll_pwait
        3  syscall
        3  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        3  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  std::sys::backtrace::__rust_begin_short_backtrace::<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>
        2  <std::thread::lifecycle::spawn_unchecked<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  bpf_prog_990435d76a2f3e8a_tracepoint_lock_contention_begin
        1  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
        1  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  <event_manager::epoll::EpollWrapper>::poll

## pasta-849981eb#: 21034 samples

top 25 kernel symbols (inclusive samples):
    20458  el0t_64_sync_handler
    20458  el0t_64_sync
    20392  el0_svc
    20304  do_el0_svc
    20299  el0_svc_common.constprop.0
    20217  invoke_syscall
    14077  _raw_write_unlock_irq
    13033  __arm64_sys_clone
    13032  __do_sys_clone
    13025  kernel_clone
     6198  __arm64_sys_waitid
     6197  __do_sys_waitid
     6196  kernel_waitid
     6195  do_wait
     6192  __do_wait
     4572  _raw_read_lock
     4571  queued_read_lock_slowpath
     4558  queued_spin_lock_slowpath
     1620  wait_consider_task
      359  copy_process
      291  __arm64_sys_epoll_pwait
      288  do_epoll_pwait.part.0
      285  _raw_spin_unlock_irqrestore
      280  __do_softirq
      280  call_on_irq_stack
top 25 user symbols (inclusive samples):
    21019  [unknown]
    20891  _start
    20891  __libc_start_main
    20861  main
    13108  __clone
     6227  pasta_child_handler
     6220  __kernel_rt_sigreturn
     6214  waitid
     3764  fwd_listen_sync
      364  epoll_pwait
      309  pasta_netns_quit_timer_handler
      224  udp_tap_handler
      212  openat64
      156  udp_flow_new
      151  tap6_handler.part.0.isra.0
      143  read
      137  tap_handler
      137  tap4_handler.part.0.isra.0
      106  flowside_sock_l4
      102  tap_send_frames
      100  writev
       75  tap_handler_pasta
       73  fwd_listen_sync_
       66  flow_defer_handler
       65  sock_l4_

## fcvm-netns: 13545 samples

top 25 kernel symbols (inclusive samples):
    13385  el0t_64_sync_handler
    13385  el0t_64_sync
    13117  el0_svc
    13092  do_el0_svc
    13091  el0_svc_common.constprop.0
    13066  invoke_syscall
    12528  __arm64_sys_sendto
    12526  __sock_sendmsg
    12525  __sys_sendto
    12504  netlink_sendmsg
    12495  netlink_unicast
    12486  netlink_dump
    12479  netlink_rcv_skb
    12248  __netlink_dump_start
    11440  sock_diag_rcv
    11439  sock_diag_rcv_msg
    11439  inet_diag_handler_cmd
    11427  __inet_diag_dump
    11427  inet_diag_dump
     5813  tcp_diag_dump
     5122  __pi_memset_generic
     1039  rtnetlink_rcv
     1037  rtnetlink_rcv_msg
      548  rtnl_dumpit
      503  mutex_lock
top 25 user symbols (inclusive samples):
    13545  [unknown]
    13545  __libc_start_main
    12551  __send
      285  recv
       78  __poll
       48  __socket
       48  recvmsg
       36  __close
       32  cfree
       27  read
       23  __sbrk
       22  __default_morecore
       22  brk
       20  malloc
       20  open64
       18  realloc
       15  bpf_prog_4d7ccf90884ff4eb_tracepoint_lock_contention_end
       11  __libc_calloc
        8  ioctl
        8  sendmsg
        5  setsockopt
        3  statx
        3  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
        3  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
        1  memcmp

## firecracker other threads: 12888 samples

top 25 kernel symbols (inclusive samples):
    11833  el0t_64_sync_handler
    11833  el0t_64_sync
     6445  el0_svc
     6257  do_el0_svc
     6252  el0_svc_common.constprop.0
     5876  invoke_syscall
     5282  do_mem_abort
     5280  do_page_fault
     5258  el0_da
     5201  handle_mm_fault
     5183  __handle_mm_fault
     4704  do_wp_page
     4522  ptep_clear_flush
     1445  __do_sys_clone3
     1445  __arm64_sys_clone3
     1444  kernel_clone
     1293  _raw_write_unlock_irq
      797  __arm64_sys_ioctl
      730  _raw_spin_unlock_irqrestore
      557  do_translation_fault
      514  do_execveat_common.isra.0
      514  bprm_execve
      514  __arm64_sys_execve
      509  load_elf_binary
      457  ksys_dup3
top 25 user symbols (inclusive samples):
    12354  [unknown]
    10482  _start
    10465  __libc_start_main
    10384  main
    10308  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    10292  firecracker::main
     9263  firecracker::api_server_adapter::run_with_api
     6943  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     5941  vmm::builder::build_microvm_from_snapshot
     3258  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     1945  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     1548  <std::sys::thread::unix::Thread>::new
     1526  pthread_create
     1178  ioctl
      862  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
      807  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      730  <vmm::devices::virtio::net::device::Net>::new_inherited
      716  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      600  vmm::vstate::memory::defer_numa_balancing
      592  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx
      535  <vmm::arch::aarch64::vm::KvmVm>::start_vcpus
      513  execve
      478  syscall
      472  <vmm::devices::virtio::net::device::Net>::process_tx
      462  firecracker::resize_fdtable

## tokio-rt-worker: 11680 samples

top 25 kernel symbols (inclusive samples):
     9623  el0t_64_sync_handler
     9623  el0t_64_sync
     8114  el0_svc
     7749  do_el0_svc
     7739  el0_svc_common.constprop.0
     7518  invoke_syscall
     1938  __arm64_sys_ioctl
     1937  btrfs_ioctl
     1931  btrfs_ioctl_snap_create_v2
     1926  btrfs_mksnapshot
     1925  __btrfs_ioctl_snap_create
     1922  btrfs_mksubvol
     1798  btrfs_commit_transaction
     1729  __arm64_sys_unlinkat
     1591  filename_unlinkat
     1443  do_mem_abort
     1438  do_page_fault
     1372  handle_mm_fault
     1354  __handle_mm_fault
     1349  el0_da
     1276  _raw_spin_lock
     1190  _raw_spin_unlock_irqrestore
     1170  do_wp_page
     1169  iput
     1167  iput.part.0
top 25 user symbols (inclusive samples):
    11680  [unknown]
     1973  ioctl
     1725  unlinkat
     1322  epoll_pwait
      548  syscall
      473  rename
      299  write
      296  pthread_create
      230  open64
      215  cfree
      165  __close
      128  statx
      128  mkdir
      101  clock_gettime
       94  __munmap
       92  malloc
       82  accept4
       79  unlink
       77  __mmap
       71  epoll_ctl
       70  connect
       65  __send
       56  readdir64
       55  read
       55  getdents64

## python#: 6048 samples

top 25 kernel symbols (inclusive samples):
     4896  el0t_64_sync_handler
     4896  el0t_64_sync
     4802  el0_svc
     4765  do_el0_svc
     4764  el0_svc_common.constprop.0
     4743  invoke_syscall
     2025  _raw_write_unlock_irq
     1653  __do_sys_clone
     1653  __arm64_sys_clone
     1653  kernel_clone
     1002  __arm64_sys_wait4
     1002  kernel_wait4
     1002  __do_sys_wait4
     1000  do_wait
      999  __do_wait
      888  queued_spin_lock_slowpath
      887  _raw_read_lock
      885  queued_read_lock_slowpath
      884  __arm64_sys_close_range
      876  filp_close
      778  filp_flush
      590  __arm64_sys_setsid
      439  dnotify_flush
      203  do_execveat_common.isra.0
      203  __arm64_sys_execve
top 25 user symbols (inclusive samples):
     6040  [unknown]
     6033  _PyEval_EvalFrameDefault
     3761  _PyObject_MakeTpCall
     3648  _PyObject_Call_Prepend
     1663  __vfork
     1006  wait4
      919  close_range
      695  PyEval_EvalCode
      678  _PyRun_SimpleFileObject
      678  _PyRun_AnyFileObject
      678  Py_BytesMain
      678  Py_RunMain
      590  setsid
      571  _start
      571  __libc_start_main
      203  execve
      127  _PyObject_CallFunction_SizeT
      117  PyObject_VectorcallMethod
      112  PyObject_Malloc
      101  PyObject_Vectorcall
       94  epoll_pwait
       74  open64
       69  _Py_write
       69  malloc
       68  write

## fc_q0_rootfs: 2220 samples

top 25 kernel symbols (inclusive samples):
     1883  el0t_64_sync_handler
     1883  el0t_64_sync
     1778  el0_svc
     1716  do_el0_svc
     1715  el0_svc_common.constprop.0
     1681  invoke_syscall
     1532  __arm64_sys_read
     1530  ksys_read
     1516  vfs_read
     1506  btrfs_file_read_iter
     1497  filemap_read
     1268  filemap_get_pages
      957  page_cache_sync_ra
      955  force_page_cache_ra
      933  page_cache_ra_unbounded
      683  read_pages
      550  btrfs_readahead
      329  submit_one_bio
      324  btrfs_submit_bbio
      321  btrfs_submit_chunk
      250  schedule
      248  __schedule
      246  finish_task_switch.isra.0
      228  folio_wait_bit_common
      216  io_schedule
top 25 user symbols (inclusive samples):
     2220  [unknown]
     2220  <std::sys::thread::unix::Thread>::new::thread_start
     2184  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     2184  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     2184  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2184  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2183  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     2182  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     2018  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     1986  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     1633  read
       77  llseek
       75  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       65  <event_manager::epoll::EpollWrapper>::poll
       59  epoll_pwait
       35  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       29  <vmm::devices::virtio::queue::Queue>::pop_or_enable_notification
       26  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       26  write
       25  <vmm_sys_util::linux::eventfd::EventFd>::write
       24  cfree
       24  <std::sys::pal::unix::stack_overflow::Handler>::new
       24  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice
       23  clock_gettime
       20  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as vm_memory::guest_memory::GuestMemorySliceIterator<core::option::Option<vm_memory::bitmap::backend::slice::BaseSlice<&vm_memory::bitmap::backend::atomic_bitmap::AtomicBitmap>>>>::stop_on_error

## firecracker vCPU threads: 1584 samples

top 25 kernel symbols (inclusive samples):
     1373  el0t_64_sync_handler
     1373  el0t_64_sync
     1347  el0_svc
     1272  do_el0_svc
     1272  el0_svc_common.constprop.0
     1056  invoke_syscall
      962  __arm64_sys_ioctl
      917  kvm_vcpu_ioctl
      897  __schedule
      895  finish_task_switch.isra.0
      892  schedule
      886  kvm_arch_vcpu_ioctl_run
      661  handle_exit
      356  handle_mm_fault
      355  __handle_mm_fault
      354  do_anonymous_page
      342  __get_user_pages
      342  handle_userfault
      342  hva_to_pfn
      342  user_mem_abort
      342  kvm_follow_pfn
      342  kvm_handle_guest_abort
      342  __kvm_faultin_pfn
      342  get_user_pages_unlocked
      319  kvm_vcpu_wfi
top 25 user symbols (inclusive samples):
     1584  [unknown]
     1584  <std::sys::thread::unix::Thread>::new::thread_start
     1544  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     1544  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     1544  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     1544  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1544  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1540  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     1236  ioctl
      291  <vmm::vstate::vcpu::Vcpu>::run
       90  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
       81  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
       81  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
       81  <core::cell::Cell<isize>>::get
       81  core::ptr::drop_glue::<core::cell::BorrowRefMut>
       81  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
       81  <&std::io::stdio::Stdout as core::io::write::Write>::flush
       81  <std::io::stdio::Stdout as core::io::write::Write>::flush
       78  write
       66  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
       66  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
       66  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
       66  std::sys::pal::unix::cvt::<isize>
       66  <std::sys::fd::unix::FileDesc>::write
       54  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## ps: 1286 samples

top 25 kernel symbols (inclusive samples):
      989  el0t_64_sync_handler
      989  el0t_64_sync
      970  el0_svc
      945  do_el0_svc
      944  el0_svc_common.constprop.0
      870  invoke_syscall
      509  __arm64_sys_read
      509  ksys_read
      508  vfs_read
      438  seq_read
      437  seq_read_iter
      421  proc_single_show
      326  proc_pid_status
      259  _raw_spin_unlock_irqrestore
      241  task_mem
      188  __arm64_sys_openat
      187  do_sys_openat2
      177  do_file_open
      176  path_openat
       61  proc_tgid_stat
       61  access_remote_vm
       60  __arm64_sys_close
       56  do_task_stat
       54  fput_close_sync
       53  __fput
top 25 user symbols (inclusive samples):
     1285  [unknown]
     1282  __libc_start_main
     1223  procps_pids_reap
      538  read
      232  open64
       73  __close
       61  __isoc23_sscanf
       58  readdir64
       56  getdents64
       53  fstatat64
       38  __mbrtowc
       25  __open64_nocancel
       25  opendir
       16  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       16  __strdup
       16  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       16  malloc
       10  __snprintf_chk
        9  strchr
        5  _IO_sputbackc
        4  __ctype_get_mb_cur_max
        4  cfree
        3  procps_pids_unref
        3  __default_morecore
        3  __sbrk

## :-#: 1258 samples

top 25 kernel symbols (inclusive samples):
     1258  el0t_64_sync_handler
     1258  el0t_64_sync
     1258  el0_svc
     1257  do_exit
     1190  _raw_write_unlock_irq
      654  do_el0_svc
      654  el0_svc_common.constprop.0
      654  invoke_syscall
      653  __arm64_sys_exit
      605  do_group_exit
      604  exit_to_user_mode_loop
      604  get_signal
      604  arch_do_signal_or_restart
       43  __do_softirq
       43  el1h_64_irq_handler
       43  __irq_exit_rcu
       43  el1_interrupt
       43  irq_exit_rcu
       43  call_on_irq_stack
       43  ____do_softirq
       43  do_softirq_own_stack
       43  el1h_64_irq
       43  handle_softirqs
       34  release_task
       18  proc_invalidate_siblings_dcache
top 25 user symbols (inclusive samples):
