window 20 s, 13880 clones healthy in it (694.0/s), 14000 spawned; 312212 samples at 99 Hz, 259948 not idle = 131.3 cores sampled busy; hoststat: {'span_s': 19.8, 'busy_cores': 160.1, 'guest_share_of_busy': 0.179, 'system_share_of_busy': 0.627}
CPU per start, all processes: 189.17 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 73.168 | 0.3868 | 0.556 | 0.444 | 0.0 |
| :# | 38.918 | 0.2057 | 1.0 | 0.0 | 0.0 |
| pasta-849981eb# | 26.134 | 0.1381 | 0.982 | 0.018 | 0.0 |
| firecracker other threads | 12.71 | 0.0672 | 0.926 | 0.074 | 0.0 |
| fcvm-netns | 12.208 | 0.0645 | 0.987 | 0.013 | 0.0 |
| tokio-rt-worker | 8.902 | 0.0471 | 0.838 | 0.162 | 0.0 |
| python# | 5.187 | 0.0274 | 0.85 | 0.15 | 0.0 |
| :-# | 1.909 | 0.0101 | 1.0 | 0.0 | 0.0 |
| fc_q0_rootfs | 1.901 | 0.01 | 0.876 | 0.124 | 0.0 |
| firecracker vCPU threads | 1.378 | 0.0073 | 0.85 | 0.15 | 0.0 |
| swapper (interrupts on idle CPUs) | 1.089 | 0.0058 | 1.0 | 0.0 | 0.0 |
| pgrep | 1.036 | 0.0055 | 0.819 | 0.181 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.858 | 0.0045 | 1.0 | 0.0 | 0.0 |
| ps | 0.811 | 0.0043 | 0.756 | 0.244 | 0.0 |
| (udev-worker) | 0.542 | 0.0029 | 0.617 | 0.383 | 0.0 |
| fc_api | 0.423 | 0.0022 | 0.711 | 0.289 | 0.0 |
| kworker: delayed_vfree_work | 0.327 | 0.0017 | 1.0 | 0.0 | 0.0 |
| kworker: simple_end_io_work | 0.29 | 0.0015 | 1.0 | 0.0 | 0.0 |
| kworker: (no work function) | 0.248 | 0.0013 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.114 | 0.0006 | 0.554 | 0.446 | 0.0 |
| ksoftirqd | 0.114 | 0.0006 | 1.0 | 0.0 | 0.0 |
| kworker: process_srcu | 0.108 | 0.0006 | 1.0 | 0.0 | 0.0 |
| snapd | 0.076 | 0.0004 | 0.26 | 0.74 | 0.0 |
| fc_numa_window | 0.074 | 0.0004 | 0.921 | 0.079 | 0.0 |
| kworker: mmput_async_fn | 0.064 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: orig_write_end_io_work | 0.063 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: mld_ifc_work | 0.053 | 0.0003 | 1.0 | 0.0 | 0.0 |
| bpftrace | 0.046 | 0.0002 | 0.587 | 0.413 | 0.0 |
| kworker: irqfd_shutdown | 0.041 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kthreadd | 0.039 | 0.0002 | 1.0 | 0.0 | 0.0 |
| btrfs | 0.036 | 0.0002 | 0.58 | 0.42 | 0.0 |
| kworker: drain_vmap_area_work | 0.031 | 0.0002 | 1.0 | 0.0 | 0.0 |
| awk | 0.029 | 0.0002 | 0.275 | 0.725 | 0.0 |
| bash | 0.024 | 0.0001 | 0.939 | 0.061 | 0.0 |
| perf | 0.023 | 0.0001 | 0.968 | 0.032 | 0.0 |
| kworker: clone_write_end_io_work | 0.02 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_work_helper | 0.019 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.019 | 0.0001 | 1.0 | 0.0 | 0.0 |
| sshd | 0.017 | 0.0001 | 0.708 | 0.292 | 0.0 |
| rsync | 0.015 | 0.0001 | 0.333 | 0.667 | 0.0 |
| migration/# | 0.013 | 0.0001 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.008 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wb_workfn | 0.008 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: lru_add_drain_per_cpu | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.003 | 0.0 | 0.5 | 0.5 | 0.0 |
| 00-header | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: ext4_end_io_rsv_work | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_par_gp_ | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: pcpu_balance_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_monitor | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 50-motd-news | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| release-upgrade | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| perf-exec | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| (sa1) | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: css_killed_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sleep | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: __free_bus | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| findmnt | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: blk_mq_run_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sh | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| run-parts | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 10-help-text | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 85-fwupd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 91-contract-ua- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| cut | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| id | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 91-release-upgr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 92-unattended-u | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sort | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 98-fsck-at-rebo | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| update-motd-fsc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: do_cache_clean | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| stat | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_fput | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 100541 samples

top 25 kernel symbols (inclusive samples):
    55448  el0t_64_sync
    55448  el0t_64_sync_handler
    48464  el0_svc
    47296  do_el0_svc
    47263  el0_svc_common.constprop.0
    44466  invoke_syscall
    25406  __arm64_sys_ioctl
    24720  userfaultfd_ioctl
    23624  mfill_atomic_copy
    21379  __mfill_atomic_pte
    11300  mfill_atomic_install_pte
    11004  _raw_spin_unlock_irqrestore
     9717  folio_add_lru_vma
     9521  folio_add_lru
     9514  __folio_batch_add_and_move
     8208  _raw_write_unlock_irq
     7515  kernel_clone
     6903  do_mem_abort
     6895  do_page_fault
     6721  handle_mm_fault
     6669  __handle_mm_fault
     6244  anon_alloc_folio
     5901  alloc_pages_mpol
     5849  el0_da
     5840  __do_sys_clone3
top 25 user symbols (inclusive samples):
    99867  [unknown]
    71982  <std::sys::thread::unix::Thread>::new::thread_start
    71970  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    71963  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    71963  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    71963  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    59268  <std::thread::lifecycle::spawn_unchecked<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    59267  std::sys::backtrace::__rust_begin_short_backtrace::<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>
    28371  ioctl
    27213  fcvm::uffd::prefetch::populate_chunk_counted
    24938  _start
    24916  __libc_start_main
    24831  main
    24820  std::rt::lang_start_internal
    24818  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    24818  std::rt::lang_start_internal::{closure#0}
    24818  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    24818  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    24708  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    24705  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    24601  fcvm::main
    19471  fcvm::run::{closure#0}
    18275  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    18237  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    18048  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}

## :#: 53478 samples

top 25 kernel symbols (inclusive samples):
    53478  el0_svc
    53478  el0t_64_sync
    53478  el0t_64_sync_handler
    39242  do_group_exit
    34414  arch_do_signal_or_restart
    34414  exit_to_user_mode_loop
    34414  get_signal
    32970  do_exit
    29710  mmput
    29705  __mmput
    29690  exit_mmap
    22601  unmap_vmas
    22536  __zap_vma_range
    20578  __tlb_batch_free_encoded_pages
    20567  free_pages_and_swap_cache
    20503  _raw_write_unlock_irq
    19686  _raw_spin_unlock_irqrestore
    19429  tlb_flush_mmu
    19064  do_el0_svc
    19064  invoke_syscall
    19064  el0_svc_common.constprop.0
    14236  __arm64_sys_exit
    12143  folios_put_refs
     5626  __mmu_notifier_release
     5623  kvm_mmu_notifier_release
top 25 user symbols (inclusive samples):
       94  [unknown]
        7  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        7  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        7  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        7  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        7  <std::sys::thread::unix::Thread>::new::thread_start
        5  epoll_pwait
        3  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
        3  <event_manager::epoll::EpollWrapper>::poll
        3  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  std::sys::backtrace::__rust_begin_short_backtrace::<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>
        2  <std::thread::lifecycle::spawn_unchecked<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        2  syscall

## pasta-849981eb#: 35911 samples

top 25 kernel symbols (inclusive samples):
    35201  el0t_64_sync
    35201  el0t_64_sync_handler
    35190  el0_svc
    35070  do_el0_svc
    35065  el0_svc_common.constprop.0
    34950  invoke_syscall
    24396  _raw_write_unlock_irq
    22039  __arm64_sys_clone
    22035  __do_sys_clone
    22031  kernel_clone
    11653  __arm64_sys_waitid
    11653  __do_sys_waitid
    11652  kernel_waitid
    11651  do_wait
    11645  __do_wait
     8575  _raw_read_lock
     8574  queued_read_lock_slowpath
     8557  queued_spin_lock_slowpath
     3060  wait_consider_task
      571  handle_softirqs
      571  do_softirq_own_stack
      571  ____do_softirq
      571  __do_softirq
      571  call_on_irq_stack
      568  irq_exit_rcu
top 25 user symbols (inclusive samples):
    35893  [unknown]
    35697  _start
    35697  __libc_start_main
    35638  main
    22149  __clone
    11687  pasta_child_handler
    11679  __kernel_rt_sigreturn
    11671  waitid
     7722  fwd_listen_sync
      454  epoll_pwait
      349  pasta_netns_quit_timer_handler
      248  udp_tap_handler
      239  openat64
      173  tap_handler
      170  tap4_handler.part.0.isra.0
      169  tap6_handler.part.0.isra.0
      149  read
      148  udp_flow_new
      133  tap_send_frames
      130  writev
      111  fwd_listen_sync_
       80  setns
       78  flowside_sock_l4
       70  sock_l4_
       64  tap_handler_pasta

## firecracker other threads: 17465 samples

top 25 kernel symbols (inclusive samples):
    16144  el0t_64_sync
    16144  el0t_64_sync_handler
    10706  el0_svc
    10444  do_el0_svc
    10438  el0_svc_common.constprop.0
     9979  invoke_syscall
     5346  do_mem_abort
     5342  do_page_fault
     5234  el0_da
     5225  handle_mm_fault
     5201  __handle_mm_fault
     4570  do_wp_page
     4322  ptep_clear_flush
     3922  __arm64_sys_clone3
     3919  kernel_clone
     3918  __do_sys_clone3
     3727  _raw_write_unlock_irq
     1130  __arm64_sys_seccomp
     1123  do_seccomp
     1122  bpf_prog_create_from_user
     1103  bpf_prepare_filter
     1099  bpf_prog_select_runtime
     1099  __bpf_prog_select_runtime
     1098  bpf_int_jit_compile
     1005  __arm64_sys_ioctl
top 25 user symbols (inclusive samples):
    16763  [unknown]
    14312  _start
    14296  __libc_start_main
    14231  main
    14123  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    14095  firecracker::main
    12124  firecracker::api_server_adapter::run_with_api
     9212  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     8044  vmm::builder::build_microvm_from_snapshot
     4069  <std::sys::thread::unix::Thread>::new
     4039  pthread_create
     3541  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     2275  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     1521  vmm::vstate::memory::defer_numa_balancing
     1456  ioctl
     1306  <vmm::arch::aarch64::vm::KvmVm>::start_vcpus
     1193  syscall
     1169  vmm::seccomp::apply_filter_to_process
      962  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      853  <vmm::devices::virtio::block::virtio::device::VirtioBlock>::spawn_worker
      782  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      778  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
      677  execve
      660  firecracker::resize_fdtable
      659  __dup2

## fcvm-netns: 16775 samples

top 25 kernel symbols (inclusive samples):
    16562  el0t_64_sync
    16562  el0t_64_sync_handler
    16553  el0_svc
    16518  do_el0_svc
    16517  el0_svc_common.constprop.0
    16499  invoke_syscall
    15953  __sock_sendmsg
    15948  __arm64_sys_sendto
    15945  __sys_sendto
    15924  netlink_sendmsg
    15908  netlink_unicast
    15894  netlink_rcv_skb
    15868  netlink_dump
    15682  __netlink_dump_start
    14964  sock_diag_rcv
    14964  sock_diag_rcv_msg
    14964  inet_diag_handler_cmd
    14949  inet_diag_dump
    14949  __inet_diag_dump
     7438  tcp_diag_dump
     6845  __pi_memset_generic
      925  rtnetlink_rcv
      923  rtnetlink_rcv_msg
      436  rtnl_dumpit
      428  neigh_dump_info
top 25 user symbols (inclusive samples):
    16775  fcvm::network::netns_agent::run
    16775  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    16775  main
    16775  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    16775  std::rt::lang_start_internal
    16775  std::rt::lang_start_internal::{closure#0}
    16775  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    16775  fcvm::main
    16775  __libc_start_main
    16775  [unknown]
    16775  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    16775  _start
    16775  fcvm::network::netns_agent::main_if_agent
    16775  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    16773  fcvm::network::netns_agent::serve
    16049  <fcvm::network::rtnl::Rtnl>::dump
    15977  __send
    15948  <fcvm::network::rtnl::Rtnl>::send
    15626  fcvm::network::netns_agent::reset
    15055  fcvm::network::sock_destroy::destroy_tcp_sockets
      881  fcvm::network::fingerprint::fingerprint
      273  <fcvm::network::rtnl::Rtnl>::replies
      237  recv
      116  <fcvm::network::rtnl::Rtnl>::renew_addresses
       90  <fcvm::network::rtnl::Rtnl>::flush_learned_addresses

## tokio-rt-worker: 12232 samples

top 25 kernel symbols (inclusive samples):
    10202  el0t_64_sync
    10202  el0t_64_sync_handler
     8505  el0_svc
     8180  do_el0_svc
     8176  el0_svc_common.constprop.0
     7945  invoke_syscall
     2412  __arm64_sys_ioctl
     2410  btrfs_ioctl
     2407  btrfs_ioctl_snap_create_v2
     2401  btrfs_mksnapshot
     2398  __btrfs_ioctl_snap_create
     2394  btrfs_mksubvol
     2315  btrfs_commit_transaction
     1629  do_mem_abort
     1623  do_page_fault
     1599  __arm64_sys_unlinkat
     1566  handle_mm_fault
     1546  __handle_mm_fault
     1411  filename_unlinkat
     1403  el0_da
     1284  btrfs_run_delayed_refs
     1256  __btrfs_run_delayed_refs
     1213  do_wp_page
     1168  ptep_clear_flush
     1164  iput
top 25 user symbols (inclusive samples):
    12225  [unknown]
    12070  <std::sys::thread::unix::Thread>::new::thread_start
    11853  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    11780  <std::thread::lifecycle::spawn_unchecked<<tokio::runtime::blocking::pool::Spawner>::spawn_thread::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    11778  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    11778  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    11778  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    11714  std::sys::backtrace::__rust_begin_short_backtrace::<<tokio::runtime::blocking::pool::Spawner>::spawn_thread::{closure#0}, ()>
     6060  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<<tokio::runtime::scheduler::multi_thread::worker::Launch>::launch::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     4247  <tokio::runtime::scheduler::multi_thread::worker::Context>::run_task
     2656  tokio::runtime::task::raw::poll::<fcvm::health::spawn_health_monitor_full::{closure#0}, alloc::sync::Arc<tokio::runtime::scheduler::multi_thread::handle::Handle>>
     2482  fcvm::health::spawn_health_monitor_full::{closure#0}
     2457  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<fcvm::storage::disk::snapshot_subvolume::{closure#0}::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     2437  ioctl
     1667  std::sys::fs::remove_dir_all
     1603  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<<fcvm::storage::vm_disks::VmDiskStore>::retire::{closure#0}::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     1599  unlinkat
     1455  std::sys::fs::unix::remove_dir_impl::remove_dir_all_recursive
     1454  <tokio::runtime::scheduler::multi_thread::worker::Context>::park_internal
     1264  <tokio::runtime::time::Driver>::park_internal
     1129  <tokio::runtime::io::driver::Driver>::turn
     1115  <fcvm::state::manager::StateManager>::load_state::{closure#0}
     1100  std::sys::pal::unix::cvt::<i32>
      954  fcvm::health::check_health_once::{closure#0}
      925  epoll_pwait

## python#: 7128 samples

top 25 kernel symbols (inclusive samples):
     6046  el0t_64_sync
     6046  el0t_64_sync_handler
     6034  el0_svc
     6000  do_el0_svc
     6000  el0_svc_common.constprop.0
     5969  invoke_syscall
     2986  _raw_write_unlock_irq
     2218  __do_sys_clone
     2218  __arm64_sys_clone
     2217  kernel_clone
     2213  kernel_wait4
     2213  __do_sys_wait4
     2213  __arm64_sys_wait4
     2211  __do_wait
     2211  do_wait
     1979  _raw_read_lock
     1978  queued_spin_lock_slowpath
     1978  queued_read_lock_slowpath
      780  __arm64_sys_setsid
      231  wait_consider_task
      187  do_execveat_common.isra.0
      187  __arm64_sys_execve
      182  __arm64_sys_close_range
      178  filp_close
      165  filp_flush
top 25 user symbols (inclusive samples):
     7126  [unknown]
     7124  _PyEval_EvalFrameDefault
     3744  _PyObject_MakeTpCall
     3620  _PyObject_Call_Prepend
     2228  __vfork
     2218  wait4
     1140  PyEval_EvalCode
     1135  _PyRun_SimpleFileObject
      943  Py_RunMain
      943  Py_BytesMain
      943  _PyRun_AnyFileObject
      937  __libc_start_main
      937  _start
      780  setsid
      190  close_range
      187  execve
      120  _PyObject_CallFunction_SizeT
      108  PyObject_VectorcallMethod
       96  PyObject_Vectorcall
       94  PyObject_Malloc
       93  epoll_pwait
       90  open64
       80  _Py_write
       78  write
       75  _Py_read

## :-#: 2623 samples

top 25 kernel symbols (inclusive samples):
     2623  el0_svc
     2623  el0t_64_sync
     2623  el0t_64_sync_handler
     2620  do_exit
     2560  _raw_write_unlock_irq
     1416  do_el0_svc
     1416  invoke_syscall
     1416  el0_svc_common.constprop.0
     1412  __arm64_sys_exit
     1211  do_group_exit
     1207  exit_to_user_mode_loop
     1207  get_signal
     1207  arch_do_signal_or_restart
       84  el1h_64_irq_handler
       84  handle_softirqs
       84  do_softirq_own_stack
       84  irq_exit_rcu
       84  ____do_softirq
       84  __do_softirq
       84  call_on_irq_stack
       84  __irq_exit_rcu
       84  el1_interrupt
       84  el1h_64_irq
       25  exit_task_stack_account
       19  __folio_put
top 25 user symbols (inclusive samples):

## fc_q0_rootfs: 2612 samples

top 25 kernel symbols (inclusive samples):
     2285  el0t_64_sync
     2285  el0t_64_sync_handler
     2194  el0_svc
     2121  do_el0_svc
     2119  el0_svc_common.constprop.0
     2079  invoke_syscall
     1892  __arm64_sys_read
     1889  ksys_read
     1860  vfs_read
     1841  btrfs_file_read_iter
     1827  filemap_read
     1487  filemap_get_pages
     1161  page_cache_sync_ra
     1157  force_page_cache_ra
     1134  page_cache_ra_unbounded
      858  read_pages
      691  btrfs_readahead
      407  submit_one_bio
      406  btrfs_submit_bbio
      399  btrfs_submit_chunk
      306  schedule
      306  __schedule
      301  finish_task_switch.isra.0
      293  __arch_copy_to_user
      293  copy_page_to_iter
top 25 user symbols (inclusive samples):
     2612  [unknown]
     2612  <std::sys::thread::unix::Thread>::new::thread_start
     2561  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     2560  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     2560  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2560  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     2560  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2552  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     2381  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     2337  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     1990  read
       81  <event_manager::epoll::EpollWrapper>::poll
       80  llseek
       79  epoll_pwait
       58  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       37  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       35  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       34  <vmm_sys_util::linux::eventfd::EventFd>::write
       34  write
       31  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as vm_memory::guest_memory::GuestMemorySliceIterator<core::option::Option<vm_memory::bitmap::backend::slice::BaseSlice<&vm_memory::bitmap::backend::atomic_bitmap::AtomicBitmap>>>>::stop_on_error
       29  cfree
       29  <std::sys::pal::unix::stack_overflow::Handler>::new
       29  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as core::iter::traits::iterator::Iterator>::next
       24  __aarch64_ldset8_acq_rel
       23  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice

## firecracker vCPU threads: 1894 samples

top 25 kernel symbols (inclusive samples):
     1614  el0t_64_sync
     1614  el0t_64_sync_handler
     1591  el0_svc
     1481  do_el0_svc
     1480  el0_svc_common.constprop.0
     1207  invoke_syscall
     1092  __arm64_sys_ioctl
     1040  kvm_vcpu_ioctl
     1039  __schedule
     1035  schedule
     1034  finish_task_switch.isra.0
     1014  kvm_arch_vcpu_ioctl_run
      761  handle_exit
      395  handle_mm_fault
      395  __handle_mm_fault
      390  do_anonymous_page
      384  kvm_handle_guest_abort
      384  get_user_pages_unlocked
      384  user_mem_abort
      384  kvm_follow_pfn
      384  __get_user_pages
      384  hva_to_pfn
      384  __kvm_faultin_pfn
      383  handle_userfault
      377  kvm_vcpu_halt
top 25 user symbols (inclusive samples):
     1894  [unknown]
     1894  <std::sys::thread::unix::Thread>::new::thread_start
     1850  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     1850  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1850  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     1850  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1850  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     1848  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     1461  ioctl
      367  <vmm::vstate::vcpu::Vcpu>::run
      123  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      105  write
      102  <std::io::stdio::Stdout as core::io::write::Write>::flush
      101  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      100  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      100  <core::cell::Cell<isize>>::get
      100  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      100  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      100  core::ptr::drop_glue::<core::cell::BorrowRefMut>
       87  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
       86  std::sys::pal::unix::cvt::<isize>
       86  <std::sys::fd::unix::FileDesc>::write
       86  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
       86  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
       81  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## swapper (interrupts on idle CPUs): 1496 samples

top 25 kernel symbols (inclusive samples):
     1496  cpu_startup_entry
     1495  do_idle
     1481  __secondary_switched
     1481  secondary_start_kernel
     1302  __schedule
     1300  schedule_idle
     1290  finish_task_switch.isra.0
      195  handle_softirqs
      195  do_softirq_own_stack
      195  ____do_softirq
      195  __do_softirq
      195  call_on_irq_stack
      194  el1h_64_irq_handler
      194  irq_exit_rcu
      194  __irq_exit_rcu
      194  el1_interrupt
      194  el1h_64_irq
      191  default_idle_call
      130  rcu_core_si
      128  rcu_core
      101  rcu_do_batch
       41  kmem_cache_free
       33  __put_task_struct_rcu_cb
       33  __put_task_struct
       23  free_task
top 25 user symbols (inclusive samples):

## pgrep: 1423 samples

top 25 kernel symbols (inclusive samples):
     1166  el0t_64_sync
     1166  el0t_64_sync_handler
     1164  el0_svc
     1140  do_el0_svc
     1137  el0_svc_common.constprop.0
     1048  invoke_syscall
      570  __arm64_sys_read
      570  ksys_read
      567  vfs_read
      433  seq_read
      432  seq_read_iter
      407  proc_single_show
      282  proc_pid_status
      274  __arm64_sys_openat
      273  do_sys_openat2
      260  do_file_open
      258  path_openat
      222  _raw_spin_unlock_irqrestore
      203  task_mem
      125  proc_pid_cmdline_read
      119  access_remote_vm
      102  proc_tgid_stat
      101  __access_remote_vm
       97  __do_sys_newfstatat
       97  __arm64_sys_newfstatat
top 25 user symbols (inclusive samples):
     1423  [unknown]
     1423  __libc_start_main
     1360  procps_pids_get
      603  read
      357  open64
      101  fstatat64
       86  __close
       80  _IO_file_open
       80  _IO_file_fopen
       54  __isoc23_sscanf
       39  getdents64
       39  readdir64
       26  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       20  strncpy
       12  __snprintf_chk
       11  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
        6  strchr
        4  snprintf
        3  _IO_sputbackc
        3  realloc
        2  malloc
        2  __strdup
        2  procps_pids_new
        2  dlopen
        2  _dl_catch_exception
