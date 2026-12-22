window 20 s, 19990 clones healthy in it (999.5/s), 20000 spawned; 297818 samples at 99 Hz, 163447 not idle = 82.5 cores sampled busy; hoststat: {'span_s': 19.8, 'busy_cores': 119.4, 'guest_share_of_busy': 0.24, 'system_share_of_busy': 0.684}
CPU per start, all processes: 82.59 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 43.473 | 0.5264 | 0.874 | 0.126 | 0.0 |
| :# | 16.083 | 0.1947 | 1.0 | 0.0 | 0.0 |
| firecracker other threads | 7.669 | 0.0929 | 0.887 | 0.113 | 0.0 |
| fcvm-netns | 2.354 | 0.0285 | 0.942 | 0.058 | 0.0 |
| swapper (interrupts on idle CPUs) | 2.293 | 0.0278 | 1.0 | 0.0 | 0.0 |
| python# | 1.788 | 0.0216 | 0.488 | 0.512 | 0.0 |
| fc_q0_rootfs | 1.701 | 0.0206 | 0.913 | 0.087 | 0.0 |
| pasta-2464ece# | 1.08 | 0.0131 | 0.663 | 0.337 | 0.0 |
| firecracker vCPU threads | 0.952 | 0.0115 | 0.835 | 0.165 | 0.0 |
| pgrep | 0.839 | 0.0102 | 0.83 | 0.17 | 0.0 |
| ps | 0.752 | 0.0091 | 0.766 | 0.234 | 0.0 |
| (udev-worker) | 0.577 | 0.007 | 0.659 | 0.341 | 0.0 |
| fc_api | 0.331 | 0.004 | 0.684 | 0.316 | 0.0 |
| kworker: (no work function) | 0.256 | 0.0031 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_vfree_work | 0.244 | 0.0029 | 1.0 | 0.0 | 0.0 |
| kworker: orig_write_end_io_work | 0.242 | 0.0029 | 1.0 | 0.0 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.212 | 0.0026 | 1.0 | 0.0 | 0.0 |
| kworker: simple_end_io_work | 0.211 | 0.0026 | 1.0 | 0.0 | 0.0 |
| kcompactd# | 0.193 | 0.0023 | 1.0 | 0.0 | 0.0 |
| ksoftirqd | 0.125 | 0.0015 | 1.0 | 0.0 | 0.0 |
| tokio-rt-worker | 0.124 | 0.0015 | 0.816 | 0.184 | 0.0 |
| systemd-udevd | 0.114 | 0.0014 | 0.496 | 0.504 | 0.0 |
| output-writer | 0.092 | 0.0011 | 0.732 | 0.268 | 0.0 |
| snapd | 0.091 | 0.0011 | 0.249 | 0.751 | 0.0 |
| kworker: process_srcu | 0.075 | 0.0009 | 1.0 | 0.0 | 0.0 |
| sshd | 0.065 | 0.0008 | 0.535 | 0.465 | 0.0 |
| fc_numa_window | 0.064 | 0.0008 | 0.889 | 0.111 | 0.0 |
| kworker: clone_write_end_io_work | 0.061 | 0.0007 | 1.0 | 0.0 | 0.0 |
| bpftrace | 0.057 | 0.0007 | 0.54 | 0.46 | 0.0 |
| kworker: mld_ifc_work | 0.055 | 0.0007 | 1.0 | 0.0 | 0.0 |
| kworker: irqfd_shutdown | 0.05 | 0.0006 | 1.0 | 0.0 | 0.0 |
| rsync | 0.05 | 0.0006 | 0.848 | 0.152 | 0.0 |
| :-# | 0.044 | 0.0005 | 1.0 | 0.0 | 0.0 |
| awk | 0.041 | 0.0005 | 0.16 | 0.84 | 0.0 |
| kswapd# | 0.03 | 0.0004 | 1.0 | 0.0 | 0.0 |
| btrfs | 0.026 | 0.0003 | 0.608 | 0.392 | 0.0 |
| kworker: wake_up_process | 0.02 | 0.0002 | 1.0 | 0.0 | 0.0 |
| perf | 0.018 | 0.0002 | 0.971 | 0.029 | 0.0 |
| kworker: drain_vmap_area_work | 0.016 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.014 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kthreadd | 0.013 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.011 | 0.0001 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wb_workfn | 0.007 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: ext4_end_io_rsv_work | 0.007 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.006 | 0.0001 | 1.0 | 0.0 | 0.0 |
| bash | 0.005 | 0.0001 | 0.9 | 0.1 | 0.0 |
| kworker: vmstat_update | 0.005 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.005 | 0.0001 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_lock | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_sched | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.002 | 0.0 | 0.5 | 0.5 | 0.0 |
| kworker: do_cache_clean | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| run-parts | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| irqbalance | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| kworker: btrfs_work_helper | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: css_killed_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| findmnt | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| touch | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: try_to_wake_up | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_check_read_bio | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: bio_put | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irqrestore | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: queue_work_on | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: pcpu_balance_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_init | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemctl | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: lru_add_drain_per_cpu | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khugepaged | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| udisksd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 50-motd-news | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 97-overlayroot | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| sort | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| stat | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| update-motd-fsc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| date | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 85-fwupd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 98-reboot-requi | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd-journal | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: blk_mq_run_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khungtaskd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| tr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_par_gp_ | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_unlock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 86033 samples

top 25 kernel symbols (inclusive samples):
    75098  el0t_64_sync
    75098  el0t_64_sync_handler
    68980  el0_svc
    67604  do_el0_svc
    67553  el0_svc_common.constprop.0
    63350  invoke_syscall
    47065  __arm64_sys_ioctl
    40020  userfaultfd_ioctl
    37682  mfill_atomic_copy
    31934  __mfill_atomic_pte
    15421  _raw_spin_unlock_irqrestore
    13653  anon_alloc_folio
    13495  alloc_pages_mpol
    13406  __alloc_frozen_pages_noprof
    12974  vma_alloc_folio_noprof
    12932  folio_alloc_mpol_noprof
    12162  mfill_atomic_install_pte
    11335  get_page_from_freelist
     8966  folio_add_lru_vma
     8698  folio_add_lru
     8682  __folio_batch_add_and_move
     6018  do_mem_abort
     6002  do_page_fault
     5978  __arch_copy_from_user
     5816  handle_mm_fault
top 25 user symbols (inclusive samples):
    85749  [unknown]
    57105  <std::sys::thread::unix::Thread>::new::thread_start
    57092  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    57092  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    57092  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    57092  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    51124  ioctl
    45879  <std::thread::lifecycle::spawn_unchecked<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    45878  std::sys::backtrace::__rust_begin_short_backtrace::<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>
    44741  fcvm::uffd::prefetch::populate_chunk_counted
    25564  _start
    25538  __libc_start_main
    25441  main
    25424  std::rt::lang_start_internal
    25419  std::rt::lang_start_internal::{closure#0}
    25419  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    25419  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    25419  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    25253  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    25251  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    25152  fcvm::main
    18003  fcvm::run::{closure#0}
    16384  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    16346  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    16108  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}

## :#: 31828 samples

top 25 kernel symbols (inclusive samples):
    31828  el0t_64_sync
    31828  el0t_64_sync_handler
    31828  el0_svc
    31802  do_exit
    31789  do_group_exit
    29826  mmput
    29823  __mmput
    29806  exit_mmap
    29404  arch_do_signal_or_restart
    29404  exit_to_user_mode_loop
    29404  get_signal
    20252  unmap_vmas
    20164  __zap_vma_range
    16568  __tlb_batch_free_encoded_pages
    16554  free_pages_and_swap_cache
    15899  folios_put_refs
    15552  tlb_flush_mmu
    15185  _raw_spin_unlock_irqrestore
     8151  __mmu_notifier_release
     8144  kvm_uninit_stage2_mmu
     8144  kvm_free_stage2_pgd
     8141  kvm_arch_flush_shadow_all
     8141  kvm_mmu_notifier_release
     7759  kvm_stage2_destroy
     7550  free_unref_folios
top 25 user symbols (inclusive samples):
       47  [unknown]
        3  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        3  <std::sys::thread::unix::Thread>::new::thread_start
        3  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        3  <std::thread::lifecycle::spawn_unchecked<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        3  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        3  epoll_pwait
        3  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        3  std::sys::backtrace::__rust_begin_short_backtrace::<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>

## firecracker other threads: 15178 samples

top 25 kernel symbols (inclusive samples):
    13438  el0t_64_sync
    13438  el0t_64_sync_handler
     8220  el0_svc
     7947  do_el0_svc
     7939  el0_svc_common.constprop.0
     7261  invoke_syscall
     5154  do_mem_abort
     5147  do_page_fault
     4993  handle_mm_fault
     4974  __handle_mm_fault
     4933  el0_da
     4055  do_wp_page
     3737  ptep_clear_flush
     1468  __arm64_sys_ioctl
     1330  __alloc_frozen_pages_noprof
     1328  alloc_pages_mpol
     1220  __arm64_sys_dup3
     1220  ksys_dup3
     1202  _raw_spin_unlock_irqrestore
     1112  get_page_from_freelist
     1070  do_translation_fault
      937  alloc_frozen_pages_noprof
      882  __vmalloc_node_range_noprof
      827  __kvmalloc_node_noprof
      820  expand_files
top 25 user symbols (inclusive samples):
    14592  [unknown]
    12663  _start
    12636  __libc_start_main
    12567  main
    12453  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    12427  firecracker::main
    10553  firecracker::api_server_adapter::run_with_api
     7198  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     5828  vmm::builder::build_microvm_from_snapshot
     3238  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     2881  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     2115  ioctl
     1258  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
     1226  firecracker::resize_fdtable
     1223  __dup2
     1001  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
      918  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      867  <vmm::devices::virtio::net::device::Net>::process_tx
      688  <vmm::devices::virtio::net::device::Net>::new_inherited
      643  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx
      591  <event_manager::epoll::EpollWrapper>::poll
      568  <vmm::arch::aarch64::vm::KvmVm>::restore_state
      549  execve
      548  writev
      540  <std::sys::thread::unix::Thread>::new

## fcvm-netns: 4659 samples

top 25 kernel symbols (inclusive samples):
     4387  el0t_64_sync
     4387  el0t_64_sync_handler
     4378  el0_svc
     4347  el0_svc_common.constprop.0
     4347  do_el0_svc
     4319  invoke_syscall
     2896  __sock_sendmsg
     2887  __arm64_sys_sendto
     2886  __sys_sendto
     2861  netlink_sendmsg
     2850  netlink_unicast
     2839  netlink_rcv_skb
     2835  rtnetlink_rcv
     2832  rtnetlink_rcv_msg
     2654  netlink_dump
     2316  mutex_lock
     2314  __mutex_lock_slowpath
     1954  __mutex_lock.constprop.0
     1911  osq_lock
     1817  __netlink_dump_start
     1754  rtnl_dumpit
      980  sock_recvmsg
      925  __sys_recvfrom
      925  __arm64_sys_recvfrom
      920  netlink_recvmsg
top 25 user symbols (inclusive samples):
     4659  __libc_start_main
     4659  std::rt::lang_start_internal::{closure#0}
     4659  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
     4659  fcvm::network::netns_agent::main_if_agent
     4659  main
     4659  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
     4659  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
     4659  std::rt::lang_start_internal
     4659  fcvm::main
     4659  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
     4659  fcvm::network::netns_agent::run
     4659  _start
     4659  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
     4659  [unknown]
     4655  fcvm::network::netns_agent::serve
     2898  __send
     2876  <fcvm::network::rtnl::Rtnl>::send
     2864  <fcvm::network::rtnl::Rtnl>::dump
     2326  fcvm::network::fingerprint::fingerprint
     2007  fcvm::network::netns_agent::reset
      981  <fcvm::network::rtnl::Rtnl>::replies
      938  recv
      605  <fcvm::network::rtnl::Rtnl>::renew_addresses
      340  <fcvm::network::rtnl::Rtnl>::flush_learned_addresses
      239  std::fs::read_to_string::inner

## swapper (interrupts on idle CPUs): 4538 samples

top 25 kernel symbols (inclusive samples):
     4538  cpu_startup_entry
     4526  do_idle
     4488  __secondary_switched
     4488  secondary_start_kernel
     3849  __schedule
     3844  schedule_idle
     3820  finish_task_switch.isra.0
      692  do_softirq_own_stack
      692  call_on_irq_stack
      692  __do_softirq
      692  ____do_softirq
      691  el1h_64_irq_handler
      691  irq_exit_rcu
      691  handle_softirqs
      691  el1_interrupt
      691  el1h_64_irq
      691  __irq_exit_rcu
      672  default_idle_call
      468  rcu_core_si
      460  rcu_core
      349  rcu_do_batch
      119  kmem_cache_free
      106  _raw_spin_unlock_irqrestore
       91  tlb_remove_table_rcu
       78  __memcg_slab_free_hook
top 25 user symbols (inclusive samples):

## python#: 3538 samples

top 25 kernel symbols (inclusive samples):
     1696  el0t_64_sync
     1696  el0t_64_sync_handler
     1666  el0_svc
     1619  el0_svc_common.constprop.0
     1618  do_el0_svc
     1569  invoke_syscall
      258  __arm64_sys_execve
      257  do_execveat_common.isra.0
      253  _raw_spin_unlock_irqrestore
      210  filp_close
      207  __arm64_sys_close_range
      204  __arm64_sys_epoll_pwait
      202  do_epoll_pwait.part.0
      201  do_epoll_wait
      189  filp_flush
      178  __arm64_sys_setsid
      174  sched_autogroup_create_attach
      174  ksys_setsid
      162  __arm64_sys_write
      162  ksys_write
      161  vfs_write
      158  ext4_file_write_iter
      156  ext4_buffered_write_iter
      152  bprm_execve
      150  __do_sys_clone
top 25 user symbols (inclusive samples):
     3533  [unknown]
     3525  _PyEval_EvalFrameDefault
     1346  _PyObject_MakeTpCall
     1184  _PyObject_Call_Prepend
      258  execve
      246  epoll_pwait
      216  close_range
      206  PyObject_VectorcallMethod
      179  setsid
      167  _Py_write
      165  __vfork
      163  write
      157  PyObject_Malloc
      142  _PyObject_CallFunction_SizeT
      134  PyObject_Vectorcall
      124  _Py_read
      105  open64
      104  PyObject_Format
       98  PyObject_CallOneArg
       98  __libc_start_main
       98  Py_RunMain
       98  _PyRun_SimpleFileObject
       98  _PyRun_AnyFileObject
       98  _start
       98  PyEval_EvalCode

## fc_q0_rootfs: 3367 samples

top 25 kernel symbols (inclusive samples):
     3072  el0t_64_sync
     3072  el0t_64_sync_handler
     2978  el0_svc
     2906  do_el0_svc
     2904  el0_svc_common.constprop.0
     2848  invoke_syscall
     2614  __arm64_sys_read
     2610  ksys_read
     2568  vfs_read
     2543  btrfs_file_read_iter
     2518  filemap_read
     1620  filemap_get_pages
     1361  page_cache_sync_ra
     1359  force_page_cache_ra
     1326  page_cache_ra_unbounded
      972  read_pages
      828  copy_page_to_iter
      826  __arch_copy_to_user
      809  do_mem_abort
      808  do_page_fault
      786  btrfs_readahead
      779  handle_mm_fault
      773  __handle_mm_fault
      751  el1h_64_sync
      751  el1h_64_sync_handler
top 25 user symbols (inclusive samples):
     3367  <std::sys::thread::unix::Thread>::new::thread_start
     3367  [unknown]
     3274  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     3274  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3274  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3274  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     3274  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     3271  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     3029  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     2975  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     2712  read
      126  <event_manager::epoll::EpollWrapper>::poll
      118  epoll_pwait
       76  llseek
       56  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       53  <std::sys::pal::unix::stack_overflow::Handler>::new
       53  cfree
       36  __mprotect
       34  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       33  write
       33  <vmm_sys_util::linux::eventfd::EventFd>::write
       29  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       26  <vmm_sys_util::linux::eventfd::EventFd>::read
       24  __mmap
       23  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>> as event_manager::SubscriberOps>::add_subscriber

## pasta-2464ece#: 2138 samples

top 25 kernel symbols (inclusive samples):
     1415  el0t_64_sync
     1415  el0t_64_sync_handler
     1403  el0_svc
     1349  do_el0_svc
     1346  el0_svc_common.constprop.0
     1249  invoke_syscall
      398  __arm64_sys_epoll_pwait
      389  do_epoll_pwait.part.0
      372  do_epoll_wait
      268  schedule_hrtimeout_range
      266  schedule_hrtimeout_range_clock
      201  __arm64_sys_openat
      198  do_sys_openat2
      176  schedule
      176  __schedule
      171  finish_task_switch.isra.0
      159  do_file_open
      159  path_openat
      150  do_writev
      150  __arm64_sys_writev
      150  _raw_spin_unlock_irqrestore
      148  vfs_writev
      140  do_iter_readv_writev
      139  tun_chr_write_iter
      139  __arm64_sys_read
top 25 user symbols (inclusive samples):
     2138  __libc_start_main
     2138  _start
     2138  [unknown]
     2091  main
      485  epoll_pwait
      351  pasta_netns_quit_timer_handler
      297  udp_tap_handler
      258  openat64
      207  tap6_handler.part.0.isra.0
      193  tap_handler
      189  tap4_handler.part.0.isra.0
      188  udp_flow_new
      175  read
      158  tap_send_frames
      154  writev
      125  tap_handler_pasta
      117  flow_defer_handler
      104  flowside_sock_l4
       95  sock_l4_
       79  __sendmmsg
       61  __socket
       60  tap_send_single
       59  epoll_ctl
       50  flow_log__
       48  udp_flow_close.part.0

## firecracker vCPU threads: 1884 samples

top 25 kernel symbols (inclusive samples):
     1570  el0t_64_sync
     1570  el0t_64_sync_handler
     1514  el0_svc
     1401  do_el0_svc
     1399  el0_svc_common.constprop.0
     1030  invoke_syscall
      855  __arm64_sys_ioctl
      770  kvm_vcpu_ioctl
      727  kvm_arch_vcpu_ioctl_run
      715  schedule
      715  __schedule
      714  finish_task_switch.isra.0
      659  handle_exit
      522  kvm_handle_wfx
      522  kvm_vcpu_halt
      522  kvm_vcpu_wfi
      522  kvm_vcpu_block
      288  trace_call_bpf_faultable
      204  syscall_trace_enter
      179  perf_syscall_enter
      175  perf_call_bpf_enter
      165  handle_mm_fault
      163  __handle_mm_fault
      157  do_anonymous_page
      156  syscall_trace_exit
top 25 user symbols (inclusive samples):
     1884  [unknown]
     1883  <std::sys::thread::unix::Thread>::new::thread_start
     1815  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     1814  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1814  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     1814  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1814  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     1809  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     1364  ioctl
      527  <vmm::vstate::vcpu::Vcpu>::run
      151  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      133  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      133  <std::io::stdio::Stdout as core::io::write::Write>::flush
      131  core::ptr::drop_glue::<core::cell::BorrowRefMut>
      131  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      131  <core::cell::Cell<isize>>::get
      131  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      131  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      130  write
      105  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
      103  <std::sys::fd::unix::FileDesc>::write
      103  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
      103  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
      103  std::sys::pal::unix::cvt::<isize>
       92  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## pgrep: 1660 samples

top 25 kernel symbols (inclusive samples):
     1372  el0_svc
     1372  el0t_64_sync
     1372  el0t_64_sync_handler
     1340  el0_svc_common.constprop.0
     1340  do_el0_svc
     1238  invoke_syscall
      666  __arm64_sys_read
      666  vfs_read
      665  ksys_read
      551  seq_read
      548  seq_read_iter
      528  proc_single_show
      378  proc_pid_status
      348  do_sys_openat2
      348  __arm64_sys_openat
      325  do_file_open
      324  path_openat
      272  _raw_spin_unlock_irqrestore
      255  task_mem
      118  proc_tgid_stat
      111  lookup_fast
      108  proc_pid_cmdline_read
      106  access_remote_vm
       94  __d_lookup_rcu
       92  do_task_stat
top 25 user symbols (inclusive samples):
     1660  [unknown]
     1659  __libc_start_main
     1591  procps_pids_get
      706  read
      451  open64
      107  _IO_file_open
      107  _IO_file_fopen
       97  __close
       96  fstatat64
       57  __isoc23_sscanf
       52  readdir64
       50  getdents64
       45  strncpy
       23  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       23  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       12  __snprintf_chk
        9  strchr
        7  regexec
        6  cfree
        4  _IO_sputbackc
        4  __sprintf_chk
        4  snprintf
        3  realloc
        3  malloc
        2  memcmp

## ps: 1489 samples

top 25 kernel symbols (inclusive samples):
     1140  el0t_64_sync
     1140  el0t_64_sync_handler
     1113  el0_svc
     1093  do_el0_svc
     1092  el0_svc_common.constprop.0
     1021  invoke_syscall
      600  ksys_read
      599  __arm64_sys_read
      597  vfs_read
      470  seq_read_iter
      470  seq_read
      459  proc_single_show
      350  proc_pid_status
      277  _raw_spin_unlock_irqrestore
      260  task_mem
      226  do_sys_openat2
      226  __arm64_sys_openat
      214  do_file_open
      211  path_openat
      111  access_remote_vm
       97  proc_tgid_stat
       89  lookup_fast
       83  __access_remote_vm
       80  vfs_fstatat
       80  __arm64_sys_newfstatat
top 25 user symbols (inclusive samples):
     1488  [unknown]
     1485  __libc_start_main
     1385  procps_pids_reap
      628  read
      285  open64
       85  fstatat64
       84  __close
       67  __mbrtowc
       50  readdir64
       49  getdents64
       48  __isoc23_sscanf
       17  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       15  __snprintf_chk
       14  __strdup
       12  procps_pids_unref
       12  malloc
       11  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
        7  cfree
        7  realloc
        6  strchr
        6  snprintf
        4  __ctype_b_loc
        4  _IO_fwrite
        3  __ctype_get_mb_cur_max
        3  _IO_sputbackc

## (udev-worker): 1141 samples

top 25 kernel symbols (inclusive samples):
      752  el0t_64_sync
      752  el0t_64_sync_handler
      738  el0_svc
      690  el0_svc_common.constprop.0
      690  do_el0_svc
      542  invoke_syscall
      175  path_lookupat
      159  __arm64_sys_openat
      157  do_sys_openat2
      142  do_file_open
      140  path_openat
      115  filename_lookup
      100  link_path_walk
       93  syscall_trace_enter
       66  trace_call_bpf_faultable
       62  dput
       52  do_faccessat
       52  __arm64_sys_close
       50  syscall_trace_exit
       46  vfs_statx
       43  __arm64_sys_faccessat
       42  __do_sys_newfstatat
       42  __arm64_sys_newfstatat
       42  filename_renameat2
       42  __arm64_sys_renameat
top 25 user symbols (inclusive samples):
     1141  __libc_start_main
     1141  [unknown]
      166  openat64
      104  open64
       77  __close
       59  __fstat64
       50  fstatat64
       47  access
       33  rename
       32  malloc
       32  sendmsg
       27  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       25  statx
       22  utimensat
       22  _IO_file_open
       22  _IO_file_fopen
       22  readlinkat
       22  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       20  write
       18  renameat
       16  symlinkat
       14  read
       14  __fread_chk
       13  faccessat
       13  epoll_pwait
