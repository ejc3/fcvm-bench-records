window 20 s, 14045 clones healthy in it (702.2/s), 15501 spawned; 298402 samples at 99 Hz, 266123 not idle = 134.4 cores sampled busy; hoststat: {'span_s': 19.8, 'busy_cores': 171.5, 'guest_share_of_busy': 0.206, 'system_share_of_busy': 0.631}
CPU per start, all processes: 191.39 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 71.543 | 0.3738 | 0.576 | 0.424 | 0.0 |
| :# | 44.711 | 0.2336 | 1.0 | 0.0 | 0.0 |
| pasta-849981eb# | 21.458 | 0.1121 | 0.976 | 0.024 | 0.0 |
| fcvm-netns | 12.745 | 0.0666 | 0.988 | 0.012 | 0.0 |
| firecracker other threads | 12.71 | 0.0664 | 0.924 | 0.076 | 0.0 |
| tokio-rt-worker | 11.117 | 0.0581 | 0.82 | 0.18 | 0.0 |
| python# | 4.903 | 0.0256 | 0.81 | 0.19 | 0.0 |
| fc_q0_rootfs | 2.299 | 0.012 | 0.852 | 0.148 | 0.0 |
| firecracker vCPU threads | 1.895 | 0.0099 | 0.886 | 0.114 | 0.0 |
| :-# | 1.468 | 0.0077 | 1.0 | 0.0 | 0.0 |
| pgrep | 1.067 | 0.0056 | 0.816 | 0.184 | 0.0 |
| swapper (interrupts on idle CPUs) | 0.843 | 0.0044 | 1.0 | 0.0 | 0.0 |
| ps | 0.728 | 0.0038 | 0.777 | 0.223 | 0.0 |
| (udev-worker) | 0.576 | 0.003 | 0.635 | 0.365 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.544 | 0.0028 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_vfree_work | 0.423 | 0.0022 | 1.0 | 0.0 | 0.0 |
| fc_api | 0.411 | 0.0021 | 0.724 | 0.276 | 0.0 |
| kworker: simple_end_io_work | 0.342 | 0.0018 | 1.0 | 0.0 | 0.0 |
| kworker: (no work function) | 0.333 | 0.0017 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.134 | 0.0007 | 0.545 | 0.455 | 0.0 |
| kthreadd | 0.128 | 0.0007 | 1.0 | 0.0 | 0.0 |
| ksoftirqd | 0.122 | 0.0006 | 1.0 | 0.0 | 0.0 |
| kworker: process_srcu | 0.113 | 0.0006 | 1.0 | 0.0 | 0.0 |
| snapd | 0.081 | 0.0004 | 0.283 | 0.717 | 0.0 |
| fc_numa_window | 0.069 | 0.0004 | 0.896 | 0.104 | 0.0 |
| kworker: orig_write_end_io_work | 0.063 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_work_helper | 0.047 | 0.0002 | 1.0 | 0.0 | 0.0 |
| bpftrace | 0.047 | 0.0002 | 0.561 | 0.439 | 0.0 |
| btrfs | 0.045 | 0.0002 | 0.683 | 0.317 | 0.0 |
| kworker: mld_ifc_work | 0.045 | 0.0002 | 1.0 | 0.0 | 0.0 |
| awk | 0.044 | 0.0002 | 0.311 | 0.689 | 0.0 |
| fwupd | 0.036 | 0.0002 | 0.4 | 0.6 | 0.0 |
| perf | 0.035 | 0.0002 | 0.878 | 0.122 | 0.0 |
| kworker: drain_vmap_area_work | 0.035 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: mmput_async_fn | 0.032 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: irqfd_shutdown | 0.025 | 0.0001 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.019 | 0.0001 | 1.0 | 0.0 | 0.0 |
| rcu_exp_par_gp_ | 0.015 | 0.0001 | 1.0 | 0.0 | 0.0 |
| bash | 0.015 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.014 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.013 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.013 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.009 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wb_workfn | 0.007 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: pcpu_balance_workfn | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker/48:14-k | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: ext4_end_io_rsv_work | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: lru_add_drain_per_cpu | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: blk_mq_run_work_fn | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| touch | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| systemctl | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| kworker/48:15-k | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker/84:8-ev | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker/48:13-k | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker/108:8-r | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cpu_beenfullyonline | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker/48:8-kv | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| findmnt | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sleep | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_bio_end_io | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: pci_pme_list_scan | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| rcu_sched | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker/143:8-k | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: do_cache_clean | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_gp_kthr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: timer_reduce | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mld_in_v1_mode | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| date | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: psi_avgs_work | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 99478 samples

top 25 kernel symbols (inclusive samples):
    56766  el0t_64_sync_handler
    56766  el0t_64_sync
    48158  el0_svc
    46645  do_el0_svc
    46617  el0_svc_common.constprop.0
    43516  invoke_syscall
    26468  __arm64_sys_ioctl
    25959  userfaultfd_ioctl
    24857  mfill_atomic_copy
    23297  __mfill_atomic_pte
    13481  _raw_spin_unlock_irqrestore
    12993  mfill_atomic_install_pte
    11977  folio_add_lru_vma
    11778  folio_add_lru
    11761  __folio_batch_add_and_move
     8509  do_mem_abort
     8500  do_page_fault
     8335  handle_mm_fault
     8276  __handle_mm_fault
     7381  el0_da
     6450  anon_alloc_folio
     6408  _raw_write_unlock_irq
     5986  kernel_clone
     5957  alloc_pages_mpol
     5905  vma_alloc_folio_noprof
top 25 user symbols (inclusive samples):
    98457  [unknown]
    70333  <std::sys::thread::unix::Thread>::new::thread_start
    70305  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    70305  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    70304  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    70304  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    53356  std::sys::backtrace::__rust_begin_short_backtrace::<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>
    53356  <std::thread::lifecycle::spawn_unchecked<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    30041  ioctl
    27310  fcvm::uffd::prefetch::populate_chunk_counted
    24577  _start
    24552  __libc_start_main
    24441  main
    24438  std::rt::lang_start_internal
    24428  std::rt::lang_start_internal::{closure#0}
    24428  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    24428  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    24428  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    24293  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    24284  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    24163  fcvm::main
    18720  fcvm::run::{closure#0}
    17343  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    17315  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    17103  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}

## :#: 62168 samples

top 25 kernel symbols (inclusive samples):
    62168  el0_svc
    62168  el0t_64_sync_handler
    62168  el0t_64_sync
    50336  do_group_exit
    45656  arch_do_signal_or_restart
    45656  get_signal
    45656  exit_to_user_mode_loop
    45046  do_exit
    42105  mmput
    42100  __mmput
    42087  exit_mmap
    34524  unmap_vmas
    34458  __zap_vma_range
    33092  __tlb_batch_free_encoded_pages
    33085  free_pages_and_swap_cache
    32032  _raw_spin_unlock_irqrestore
    31529  tlb_flush_mmu
    21837  folios_put_refs
    17112  _raw_write_unlock_irq
    16512  do_el0_svc
    16512  invoke_syscall
    16512  el0_svc_common.constprop.0
    11832  __arm64_sys_exit
     5681  __mmu_notifier_release
     5673  kvm_uninit_stage2_mmu
top 25 user symbols (inclusive samples):
      110  [unknown]
        7  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        7  <std::sys::thread::unix::Thread>::new::thread_start
        7  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        7  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        7  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        3  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        3  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        3  syscall
        3  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
        3  <event_manager::epoll::EpollWrapper>::poll
        3  epoll_pwait
        3  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  bpf_prog_689f4ebbf3209a33_tracepoint_lock_contention_end
        1  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
        1  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  ioctl

## pasta-849981eb#: 29837 samples

top 25 kernel symbols (inclusive samples):
    29071  el0t_64_sync_handler
    29071  el0t_64_sync
    29065  el0_svc
    28929  do_el0_svc
    28925  el0_svc_common.constprop.0
    28796  invoke_syscall
    19833  _raw_write_unlock_irq
    18166  __do_sys_clone
    18166  __arm64_sys_clone
    18154  kernel_clone
     9329  __arm64_sys_waitid
     9328  __do_sys_waitid
     9326  do_wait
     9326  kernel_waitid
     9319  __do_wait
     6895  _raw_read_lock
     6892  queued_read_lock_slowpath
     6880  queued_spin_lock_slowpath
     2424  wait_consider_task
      460  copy_process
      426  __arm64_sys_epoll_pwait
      417  do_epoll_pwait.part.0
      402  do_epoll_wait
      398  do_softirq_own_stack
      398  __do_softirq
top 25 user symbols (inclusive samples):
    29829  [unknown]
    29653  _start
    29653  __libc_start_main
    29597  main
    18286  __clone
     9367  pasta_child_handler
     9353  __kernel_rt_sigreturn
     9343  waitid
     6203  fwd_listen_sync
      538  epoll_pwait
      390  pasta_netns_quit_timer_handler
      270  openat64
      249  udp_tap_handler
      186  read
      161  tap6_handler.part.0.isra.0
      159  udp_flow_new
      159  tap_handler
      158  tap4_handler.part.0.isra.0
      119  fwd_listen_sync_
      115  tap_send_frames
      110  writev
       92  setns
       86  tap_handler_pasta
       78  flow_defer_handler
       74  flowside_sock_l4

## fcvm-netns: 17721 samples

top 25 kernel symbols (inclusive samples):
    17506  el0t_64_sync
    17506  el0t_64_sync_handler
    17493  el0_svc
    17451  do_el0_svc
    17451  el0_svc_common.constprop.0
    17425  invoke_syscall
    16703  netlink_dump
    16684  __sock_sendmsg
    16675  __arm64_sys_sendto
    16674  __sys_sendto
    16658  netlink_sendmsg
    16641  netlink_unicast
    16626  netlink_rcv_skb
    16339  __netlink_dump_start
    15398  sock_diag_rcv
    15396  sock_diag_rcv_msg
    15395  inet_diag_handler_cmd
    15386  inet_diag_dump
    15386  __inet_diag_dump
     7634  tcp_diag_dump
     7114  __pi_memset_generic
     1225  rtnetlink_rcv
     1224  rtnetlink_rcv_msg
      780  rtnl_dumpit
      748  mutex_lock
top 25 user symbols (inclusive samples):
    17721  [unknown]
    17721  _start
    17721  std::rt::lang_start_internal
    17721  main
    17721  std::rt::lang_start_internal::{closure#0}
    17721  fcvm::main
    17721  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    17721  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    17721  fcvm::network::netns_agent::main_if_agent
    17721  fcvm::network::netns_agent::run
    17721  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    17721  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    17721  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    17721  __libc_start_main
    17714  fcvm::network::netns_agent::serve
    16902  <fcvm::network::rtnl::Rtnl>::dump
    16701  __send
    16686  <fcvm::network::rtnl::Rtnl>::send
    16206  fcvm::network::netns_agent::reset
    15485  fcvm::network::sock_destroy::destroy_tcp_sockets
     1228  fcvm::network::fingerprint::fingerprint
      461  <fcvm::network::rtnl::Rtnl>::replies
      422  recv
      153  <fcvm::network::rtnl::Rtnl>::renew_addresses
      101  __poll

## firecracker other threads: 17673 samples

top 25 kernel symbols (inclusive samples):
    16301  el0t_64_sync_handler
    16301  el0t_64_sync
     8727  el0_svc
     8489  do_el0_svc
     8484  el0_svc_common.constprop.0
     7988  invoke_syscall
     7445  do_mem_abort
     7437  do_page_fault
     7351  el0_da
     7327  handle_mm_fault
     7297  __handle_mm_fault
     6601  do_wp_page
     6348  ptep_clear_flush
     1739  __arm64_sys_clone3
     1739  __do_sys_clone3
     1737  kernel_clone
     1539  _raw_write_unlock_irq
     1033  __arm64_sys_ioctl
      992  _raw_spin_unlock_irqrestore
      818  __arm64_sys_seccomp
      813  do_translation_fault
      810  do_seccomp
      808  bpf_prog_create_from_user
      774  bpf_prepare_filter
      772  bpf_prog_select_runtime
top 25 user symbols (inclusive samples):
    16880  [unknown]
    13937  _start
    13918  __libc_start_main
    13815  main
    13714  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    13685  firecracker::main
    12002  firecracker::api_server_adapter::run_with_api
     8868  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     7541  vmm::builder::build_microvm_from_snapshot
     4142  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     2631  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     1876  <std::sys::thread::unix::Thread>::new
     1842  pthread_create
     1522  ioctl
     1138  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
     1043  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
     1016  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      964  <vmm::devices::virtio::net::device::Net>::new_inherited
      888  syscall
      845  vmm::seccomp::apply_filter_to_process
      766  execve
      740  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx
      702  <vmm::arch::aarch64::vm::KvmVm>::start_vcpus
      676  firecracker::resize_fdtable
      673  __dup2

## tokio-rt-worker: 15458 samples

top 25 kernel symbols (inclusive samples):
    12630  el0t_64_sync
    12630  el0t_64_sync_handler
    10592  el0_svc
    10139  do_el0_svc
    10135  el0_svc_common.constprop.0
     9877  invoke_syscall
     2953  __arm64_sys_ioctl
     2953  btrfs_ioctl
     2949  btrfs_ioctl_snap_create_v2
     2946  btrfs_mksnapshot
     2944  __btrfs_ioctl_snap_create
     2943  btrfs_mksubvol
     2772  btrfs_commit_transaction
     2096  __arm64_sys_unlinkat
     1978  do_mem_abort
     1971  do_page_fault
     1914  filename_unlinkat
     1905  handle_mm_fault
     1879  __handle_mm_fault
     1756  el0_da
     1737  _raw_spin_lock
     1575  iput.part.0
     1575  iput
     1569  evict
     1549  do_wp_page
top 25 user symbols (inclusive samples):
    15455  [unknown]
    15317  <std::sys::thread::unix::Thread>::new::thread_start
    15086  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    15017  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    15017  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    15017  <std::thread::lifecycle::spawn_unchecked<<tokio::runtime::blocking::pool::Spawner>::spawn_thread::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    15017  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    14934  std::sys::backtrace::__rust_begin_short_backtrace::<<tokio::runtime::blocking::pool::Spawner>::spawn_thread::{closure#0}, ()>
     7976  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<<tokio::runtime::scheduler::multi_thread::worker::Launch>::launch::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     4923  <tokio::runtime::scheduler::multi_thread::worker::Context>::run_task
     3016  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<fcvm::storage::disk::snapshot_subvolume::{closure#0}::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     3012  tokio::runtime::task::raw::poll::<fcvm::health::spawn_health_monitor_full::{closure#0}, alloc::sync::Arc<tokio::runtime::scheduler::multi_thread::handle::Handle>>
     2985  ioctl
     2765  fcvm::health::spawn_health_monitor_full::{closure#0}
     2579  <tokio::runtime::scheduler::multi_thread::worker::Context>::park_internal
     2201  <tokio::runtime::time::Driver>::park_internal
     2168  std::sys::fs::remove_dir_all
     2079  unlinkat
     2075  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<<fcvm::storage::vm_disks::VmDiskStore>::retire::{closure#0}::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     1932  std::sys::fs::unix::remove_dir_impl::remove_dir_all_recursive
     1864  <tokio::runtime::io::driver::Driver>::turn
     1586  epoll_pwait
     1303  std::sys::pal::unix::cvt::<i32>
     1293  <fcvm::state::manager::StateManager>::load_state::{closure#0}
     1009  fcvm::health::check_health_once::{closure#0}

## python#: 6817 samples

top 25 kernel symbols (inclusive samples):
     5506  el0t_64_sync
     5506  el0t_64_sync_handler
     5465  el0_svc
     5428  do_el0_svc
     5427  el0_svc_common.constprop.0
     5393  invoke_syscall
     2456  _raw_write_unlock_irq
     1851  __arm64_sys_clone
     1851  __do_sys_clone
     1851  kernel_clone
     1470  __do_sys_wait4
     1470  kernel_wait4
     1470  __arm64_sys_wait4
     1465  do_wait
     1462  __do_wait
     1292  queued_spin_lock_slowpath
     1290  _raw_read_lock
     1289  queued_read_lock_slowpath
      758  __arm64_sys_setsid
      655  __arm64_sys_close_range
      650  filp_close
      582  filp_flush
      322  dnotify_flush
      227  __arm64_sys_execve
      225  do_execveat_common.isra.0
top 25 user symbols (inclusive samples):
     6811  [unknown]
     6806  _PyEval_EvalFrameDefault
     3911  _PyObject_MakeTpCall
     3799  _PyObject_Call_Prepend
     1860  __vfork
     1471  wait4
      805  _PyRun_AnyFileObject
      805  Py_RunMain
      805  _PyRun_SimpleFileObject
      805  PyEval_EvalCode
      759  setsid
      690  close_range
      679  Py_BytesMain
      572  _start
      572  __libc_start_main
      228  execve
      122  PyObject_VectorcallMethod
      121  _PyObject_CallFunction_SizeT
      114  PyObject_Malloc
      101  epoll_pwait
       95  PyObject_Vectorcall
       83  open64
       72  _Py_write
       72  PyBytes_FromStringAndSize
       71  PyObject_CallOneArg

## fc_q0_rootfs: 3197 samples

top 25 kernel symbols (inclusive samples):
     2708  el0t_64_sync
     2708  el0t_64_sync_handler
     2567  el0_svc
     2483  do_el0_svc
     2482  el0_svc_common.constprop.0
     2421  invoke_syscall
     2208  __arm64_sys_read
     2206  ksys_read
     2178  vfs_read
     2138  btrfs_file_read_iter
     2128  filemap_read
     1734  filemap_get_pages
     1286  page_cache_sync_ra
     1285  force_page_cache_ra
     1256  page_cache_ra_unbounded
      944  read_pages
      748  btrfs_readahead
      428  submit_one_bio
      426  btrfs_submit_bbio
      422  btrfs_submit_chunk
      402  schedule
      401  __schedule
      395  finish_task_switch.isra.0
      321  folio_wait_bit_common
      311  copy_page_to_iter
top 25 user symbols (inclusive samples):
     3197  <std::sys::thread::unix::Thread>::new::thread_start
     3197  [unknown]
     3146  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     3146  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     3146  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3146  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3146  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     3141  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     2923  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     2858  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     2349  read
      110  llseek
       97  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       78  <event_manager::epoll::EpollWrapper>::poll
       69  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       69  epoll_pwait
       58  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice
       56  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as vm_memory::guest_memory::GuestMemorySliceIterator<core::option::Option<vm_memory::bitmap::backend::slice::BaseSlice<&vm_memory::bitmap::backend::atomic_bitmap::AtomicBitmap>>>>::stop_on_error
       54  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as core::iter::traits::iterator::Iterator>::next
       46  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       46  <vmm_sys_util::linux::eventfd::EventFd>::write
       46  write
       29  __mprotect
       29  cfree
       29  <std::sys::pal::unix::stack_overflow::Handler>::new

## firecracker vCPU threads: 2635 samples

top 25 kernel symbols (inclusive samples):
     2333  el0t_64_sync_handler
     2333  el0t_64_sync
     2307  el0_svc
     2192  do_el0_svc
     2189  el0_svc_common.constprop.0
     1899  invoke_syscall
     1789  __arm64_sys_ioctl
     1709  kvm_vcpu_ioctl
     1688  __schedule
     1685  finish_task_switch.isra.0
     1673  kvm_arch_vcpu_ioctl_run
     1671  schedule
     1337  handle_exit
      928  __handle_mm_fault
      928  handle_mm_fault
      924  do_anonymous_page
      911  kvm_handle_guest_abort
      910  __get_user_pages
      910  hva_to_pfn
      910  user_mem_abort
      910  handle_userfault
      910  kvm_follow_pfn
      910  get_user_pages_unlocked
      910  __kvm_faultin_pfn
      426  kvm_vcpu_halt
top 25 user symbols (inclusive samples):
     2635  <std::sys::thread::unix::Thread>::new::thread_start
     2635  [unknown]
     2599  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     2599  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     2599  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2599  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     2599  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2597  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     2181  ioctl
      395  <vmm::vstate::vcpu::Vcpu>::run
      137  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      121  <std::io::stdio::Stdout as core::io::write::Write>::flush
      121  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      120  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      120  core::ptr::drop_glue::<core::cell::BorrowRefMut>
      120  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      120  <core::cell::Cell<isize>>::get
      120  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      118  write
      105  <std::sys::fd::unix::FileDesc>::write
      105  std::sys::pal::unix::cvt::<isize>
      105  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
      105  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
      105  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
       65  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## :-#: 2041 samples

top 25 kernel symbols (inclusive samples):
     2041  do_exit
     2041  el0_svc
     2041  el0t_64_sync_handler
     2041  el0t_64_sync
     1971  _raw_write_unlock_irq
     1023  do_group_exit
     1021  arch_do_signal_or_restart
     1021  get_signal
     1021  exit_to_user_mode_loop
     1020  do_el0_svc
     1020  invoke_syscall
     1020  el0_svc_common.constprop.0
     1018  __arm64_sys_exit
       34  el1h_64_irq_handler
       34  do_softirq_own_stack
       34  el1_interrupt
       34  __do_softirq
       34  ____do_softirq
       34  call_on_irq_stack
       34  el1h_64_irq
       34  irq_exit_rcu
       34  __irq_exit_rcu
       34  handle_softirqs
       24  exit_task_stack_account
       22  _raw_spin_unlock_irqrestore
top 25 user symbols (inclusive samples):

## pgrep: 1483 samples

top 25 kernel symbols (inclusive samples):
     1210  el0t_64_sync_handler
     1210  el0t_64_sync
     1209  el0_svc
     1182  do_el0_svc
     1182  el0_svc_common.constprop.0
     1095  invoke_syscall
      602  __arm64_sys_read
      602  ksys_read
      596  vfs_read
      484  seq_read
      481  seq_read_iter
      465  proc_single_show
      327  proc_pid_status
      284  __arm64_sys_openat
      281  do_sys_openat2
      268  do_file_open
      265  path_openat
      254  _raw_spin_unlock_irqrestore
      237  task_mem
      107  proc_pid_cmdline_read
      106  proc_tgid_stat
      104  access_remote_vm
       88  __access_remote_vm
       83  lookup_fast
       82  do_task_stat
top 25 user symbols (inclusive samples):
     1483  [unknown]
     1480  __libc_start_main
     1420  procps_pids_get
      622  read
      371  open64
       92  _IO_file_fopen
       90  _IO_file_open
       90  __close
       80  fstatat64
       70  __isoc23_sscanf
       66  readdir64
       63  getdents64
       28  strncpy
       27  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       13  __snprintf_chk
       13  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
        5  strchrnul
        4  snprintf
        4  strchr
        4  malloc
        4  regexec
        3  cfree
        3  _IO_sputbackc
        3  __sprintf_chk
        2  _dl_catch_exception
