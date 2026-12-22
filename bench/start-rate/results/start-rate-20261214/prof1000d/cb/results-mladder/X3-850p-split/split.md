window 20 s, 17001 clones healthy in it (850.0/s), 17000 spawned; 320229 samples at 99 Hz, 131151 not idle = 66.2 cores sampled busy; hoststat: {'span_s': 19.6, 'busy_cores': 93.5, 'guest_share_of_busy': 0.216, 'system_share_of_busy': 0.702}
CPU per start, all processes: 77.92 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 43.22 | 0.5547 | 0.873 | 0.127 | 0.0 |
| :# | 13.883 | 0.1782 | 1.0 | 0.0 | 0.0 |
| firecracker other threads | 5.96 | 0.0765 | 0.864 | 0.136 | 0.0 |
| swapper (interrupts on idle CPUs) | 2.582 | 0.0331 | 1.0 | 0.0 | 0.0 |
| fcvm-netns | 2.101 | 0.027 | 0.937 | 0.063 | 0.0 |
| python# | 1.671 | 0.0214 | 0.457 | 0.543 | 0.0 |
| fc_q0_rootfs | 1.375 | 0.0177 | 0.895 | 0.105 | 0.0 |
| pasta-2464ece# | 1.018 | 0.0131 | 0.689 | 0.311 | 0.0 |
| ps | 0.969 | 0.0124 | 0.782 | 0.218 | 0.0 |
| firecracker vCPU threads | 0.875 | 0.0112 | 0.801 | 0.199 | 0.0 |
| pgrep | 0.718 | 0.0092 | 0.831 | 0.169 | 0.0 |
| (udev-worker) | 0.537 | 0.0069 | 0.645 | 0.355 | 0.0 |
| kworker: orig_write_end_io_work | 0.434 | 0.0056 | 1.0 | 0.0 | 0.0 |
| fc_api | 0.318 | 0.0041 | 0.662 | 0.338 | 0.0 |
| kworker: (no work function) | 0.312 | 0.004 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_vfree_work | 0.237 | 0.003 | 1.0 | 0.0 | 0.0 |
| kworker: simple_end_io_work | 0.198 | 0.0025 | 1.0 | 0.0 | 0.0 |
| snapd | 0.132 | 0.0017 | 0.347 | 0.653 | 0.0 |
| tokio-rt-worker | 0.13 | 0.0017 | 0.798 | 0.202 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.124 | 0.0016 | 1.0 | 0.0 | 0.0 |
| output-writer | 0.116 | 0.0015 | 0.776 | 0.224 | 0.0 |
| systemd-udevd | 0.109 | 0.0014 | 0.541 | 0.459 | 0.0 |
| ksoftirqd | 0.106 | 0.0014 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.101 | 0.0013 | 1.0 | 0.0 | 0.0 |
| kworker: process_srcu | 0.091 | 0.0012 | 1.0 | 0.0 | 0.0 |
| bpftrace | 0.071 | 0.0009 | 0.6 | 0.4 | 0.0 |
| fc_numa_window | 0.069 | 0.0009 | 0.897 | 0.103 | 0.0 |
| kworker: mld_ifc_work | 0.055 | 0.0007 | 1.0 | 0.0 | 0.0 |
| awk | 0.046 | 0.0006 | 0.256 | 0.744 | 0.0 |
| :-# | 0.044 | 0.0006 | 1.0 | 0.0 | 0.0 |
| kworker: irqfd_shutdown | 0.04 | 0.0005 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.039 | 0.0005 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.027 | 0.0004 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.027 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kthreadd | 0.024 | 0.0003 | 1.0 | 0.0 | 0.0 |
| btrfs | 0.023 | 0.0003 | 0.513 | 0.487 | 0.0 |
| perf | 0.023 | 0.0003 | 0.821 | 0.179 | 0.0 |
| kworker: drain_vmap_area_work | 0.02 | 0.0003 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.018 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.011 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.008 | 0.0001 | 1.0 | 0.0 | 0.0 |
| bash | 0.008 | 0.0001 | 0.929 | 0.071 | 0.0 |
| kworker: wb_workfn | 0.008 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.008 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: ext4_end_io_rsv_work | 0.005 | 0.0001 | 1.0 | 0.0 | 0.0 |
| grep | 0.004 | 0.0001 | 0.429 | 0.571 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.004 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| sed | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_sched | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_work_helper | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| irqbalance | 0.001 | 0.0 | 0.5 | 0.5 | 0.0 |
| kworker: btrfs_put_bioc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: psi_avgs_work | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khungtaskd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: bpf_prog_disassoc_struct_ops | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| head | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khugepaged | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: blk_mq_run_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| date | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_lock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sleep | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: btrfs_check_read_bio | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 72743 samples

top 25 kernel symbols (inclusive samples):
    63455  el0t_64_sync
    63455  el0t_64_sync_handler
    59652  el0_svc
    58509  do_el0_svc
    58472  el0_svc_common.constprop.0
    54769  invoke_syscall
    40956  __arm64_sys_ioctl
    33614  userfaultfd_ioctl
    31578  mfill_atomic_copy
    26308  __mfill_atomic_pte
    11545  _raw_spin_unlock_irqrestore
    10721  mfill_atomic_install_pte
    10555  anon_alloc_folio
    10016  alloc_pages_mpol
     9931  __alloc_frozen_pages_noprof
     9874  vma_alloc_folio_noprof
     9823  folio_alloc_mpol_noprof
     8377  get_page_from_freelist
     7746  folio_add_lru_vma
     7533  folio_add_lru
     7517  __folio_batch_add_and_move
     5727  btrfs_ioctl
     5721  btrfs_ioctl_snap_create_v2
     5720  btrfs_mksnapshot
     5716  __btrfs_ioctl_snap_create
top 25 user symbols (inclusive samples):
    72504  [unknown]
    49697  <std::sys::thread::unix::Thread>::new::thread_start
    49683  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    49683  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    49683  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    49683  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    44366  ioctl
    38718  <std::thread::lifecycle::spawn_unchecked<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    38717  std::sys::backtrace::__rust_begin_short_backtrace::<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>
    37693  fcvm::uffd::prefetch::populate_chunk_counted
    20950  _start
    20919  __libc_start_main
    20859  main
    20855  std::rt::lang_start_internal
    20844  std::rt::lang_start_internal::{closure#0}
    20844  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    20844  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    20844  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    20716  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    20716  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    20650  fcvm::main
    15423  fcvm::run::{closure#0}
    14214  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    14189  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    14021  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}

## :#: 23367 samples

top 25 kernel symbols (inclusive samples):
    23367  el0t_64_sync
    23367  el0t_64_sync_handler
    23367  el0_svc
    23342  do_exit
    23334  do_group_exit
    21802  mmput
    21801  __mmput
    21784  exit_mmap
    21544  arch_do_signal_or_restart
    21544  exit_to_user_mode_loop
    21544  get_signal
    14191  unmap_vmas
    14117  __zap_vma_range
    10830  __tlb_batch_free_encoded_pages
    10816  free_pages_and_swap_cache
    10236  tlb_flush_mmu
    10217  folios_put_refs
     9677  _raw_spin_unlock_irqrestore
     6713  __mmu_notifier_release
     6706  kvm_mmu_notifier_release
     6706  kvm_free_stage2_pgd
     6706  kvm_arch_flush_shadow_all
     6706  kvm_uninit_stage2_mmu
     6417  kvm_stage2_destroy
     6188  kvm_pgtable_stage2_destroy_range
top 25 user symbols (inclusive samples):
       52  [unknown]
        1  syscall
        1  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        1  <std::sys::thread::unix::Thread>::new::thread_start
        1  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        1  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        1  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        1  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>

## firecracker other threads: 10031 samples

top 25 kernel symbols (inclusive samples):
     8628  el0t_64_sync
     8628  el0t_64_sync_handler
     5899  el0_svc
     5695  do_el0_svc
     5690  el0_svc_common.constprop.0
     5120  invoke_syscall
     2664  do_mem_abort
     2656  do_page_fault
     2511  el0_da
     2510  handle_mm_fault
     2486  __handle_mm_fault
     1841  do_wp_page
     1587  ptep_clear_flush
     1163  __arm64_sys_ioctl
      791  do_translation_fault
      716  ksys_dup3
      716  __arm64_sys_dup3
      708  __alloc_frozen_pages_noprof
      708  alloc_pages_mpol
      680  _raw_spin_unlock_irqrestore
      618  get_page_from_freelist
      561  kvm_device_ioctl
      533  __vmalloc_node_range_noprof
      476  __kvmalloc_node_noprof
      475  expand_files
top 25 user symbols (inclusive samples):
     9613  [unknown]
     8698  _start
     8675  __libc_start_main
     8647  main
     8531  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
     8501  firecracker::main
     7359  firecracker::api_server_adapter::run_with_api
     4852  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     3890  vmm::builder::build_microvm_from_snapshot
     2138  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     2000  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     1737  ioctl
      941  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      722  firecracker::resize_fdtable
      719  __dup2
      712  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      651  <vmm::devices::virtio::net::device::Net>::process_tx
      604  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
      494  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx
      464  <vmm::arch::aarch64::vm::KvmVm>::restore_state
      422  <vmm::arch::aarch64::gic::gicv3::regs::its_regs::ItsRegisterState>::restore
      409  <std::sys::thread::unix::Thread>::new
      394  pthread_create
      385  <vmm::devices::virtio::net::device::Net>::new_inherited
      382  execve

## swapper (interrupts on idle CPUs): 4345 samples

top 25 kernel symbols (inclusive samples):
     4345  cpu_startup_entry
     4335  do_idle
     4305  secondary_start_kernel
     4305  __secondary_switched
     3607  __schedule
     3604  schedule_idle
     3579  finish_task_switch.isra.0
      743  ____do_softirq
      743  call_on_irq_stack
      743  do_softirq_own_stack
      743  handle_softirqs
      743  __do_softirq
      741  __irq_exit_rcu
      741  el1_interrupt
      741  el1h_64_irq_handler
      741  el1h_64_irq
      741  irq_exit_rcu
      720  default_idle_call
      509  rcu_core_si
      504  rcu_core
      386  rcu_do_batch
      125  kmem_cache_free
      106  _raw_spin_unlock_irqrestore
       82  tlb_remove_table_rcu
       78  __memcg_slab_free_hook
top 25 user symbols (inclusive samples):

## fcvm-netns: 3537 samples

top 25 kernel symbols (inclusive samples):
     3319  el0t_64_sync
     3319  el0t_64_sync_handler
     3312  el0_svc
     3282  do_el0_svc
     3282  el0_svc_common.constprop.0
     3259  invoke_syscall
     2149  __sock_sendmsg
     2135  __arm64_sys_sendto
     2134  __sys_sendto
     2117  netlink_sendmsg
     2103  netlink_unicast
     2091  netlink_rcv_skb
     2087  rtnetlink_rcv
     2084  rtnetlink_rcv_msg
     1933  netlink_dump
     1784  mutex_lock
     1780  __mutex_lock_slowpath
     1508  __mutex_lock.constprop.0
     1468  osq_lock
     1311  rtnl_dumpit
     1276  __netlink_dump_start
      720  sock_recvmsg
      682  __arm64_sys_recvfrom
      677  __sys_recvfrom
      676  netlink_recvmsg
top 25 user symbols (inclusive samples):
     3537  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
     3537  fcvm::network::netns_agent::run
     3537  _start
     3537  std::rt::lang_start_internal::{closure#0}
     3537  fcvm::network::netns_agent::main_if_agent
     3537  std::rt::lang_start_internal
     3537  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
     3537  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
     3537  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
     3537  [unknown]
     3537  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
     3537  __libc_start_main
     3537  fcvm::main
     3537  main
     3534  fcvm::network::netns_agent::serve
     2146  __send
     2128  <fcvm::network::rtnl::Rtnl>::send
     2078  <fcvm::network::rtnl::Rtnl>::dump
     1662  fcvm::network::fingerprint::fingerprint
     1578  fcvm::network::netns_agent::reset
      731  <fcvm::network::rtnl::Rtnl>::replies
      694  recv
      510  <fcvm::network::rtnl::Rtnl>::renew_addresses
      266  <fcvm::network::rtnl::Rtnl>::flush_learned_addresses
      201  std::fs::read_to_string::inner

## python#: 2813 samples

top 25 kernel symbols (inclusive samples):
     1263  el0t_64_sync
     1263  el0t_64_sync_handler
     1227  el0_svc
     1189  do_el0_svc
     1186  el0_svc_common.constprop.0
     1142  invoke_syscall
      183  __arm64_sys_execve
      181  do_execveat_common.isra.0
      158  __arm64_sys_epoll_pwait
      158  filp_close
      158  __arm64_sys_close_range
      150  do_epoll_pwait.part.0
      150  do_epoll_wait
      143  filp_flush
      132  __arm64_sys_setsid
      130  ksys_setsid
      130  sched_autogroup_create_attach
      120  bprm_execve
      113  _raw_spin_unlock_irqrestore
       99  dnotify_flush
       96  path_openat
       96  do_file_open
       95  __arm64_sys_clone
       95  __do_sys_clone
       94  kernel_clone
top 25 user symbols (inclusive samples):
     2808  [unknown]
     2803  _PyEval_EvalFrameDefault
     1015  _PyObject_MakeTpCall
      853  _PyObject_Call_Prepend
      200  epoll_pwait
      183  execve
      165  close_range
      137  PyObject_VectorcallMethod
      134  setsid
      129  PyObject_Malloc
      121  PyObject_Vectorcall
      111  _PyObject_CallFunction_SizeT
      110  _Py_read
      103  __vfork
      102  PyObject_CallOneArg
      102  PyEval_EvalCode
       97  _Py_write
       96  write
       94  PyErr_Format
       94  read
       92  PyObject_Format
       92  PyNumber_AsSsize_t
       88  open64
       82  Py_BytesMain
       81  _PyRun_AnyFileObject

## fc_q0_rootfs: 2315 samples

top 25 kernel symbols (inclusive samples):
     2070  el0t_64_sync
     2070  el0t_64_sync_handler
     2017  el0_svc
     1977  do_el0_svc
     1975  el0_svc_common.constprop.0
     1935  invoke_syscall
     1743  ksys_read
     1743  __arm64_sys_read
     1715  vfs_read
     1707  btrfs_file_read_iter
     1693  filemap_read
     1254  filemap_get_pages
     1036  page_cache_sync_ra
     1032  force_page_cache_ra
     1016  page_cache_ra_unbounded
      804  read_pages
      645  btrfs_readahead
      394  copy_page_to_iter
      392  __arch_copy_to_user
      371  submit_one_bio
      370  btrfs_submit_bbio
      362  btrfs_submit_chunk
      346  do_mem_abort
      341  do_page_fault
      318  el1h_64_sync_handler
top 25 user symbols (inclusive samples):
     2315  <std::sys::thread::unix::Thread>::new::thread_start
     2315  [unknown]
     2261  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     2261  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     2261  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2261  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     2261  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2256  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     2108  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     2056  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     1826  read
       68  <event_manager::epoll::EpollWrapper>::poll
       60  epoll_pwait
       55  llseek
       43  write
       43  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       43  <vmm_sys_util::linux::eventfd::EventFd>::write
       35  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       31  cfree
       31  <std::sys::pal::unix::stack_overflow::Handler>::new
       26  <vmm_sys_util::linux::eventfd::EventFd>::read
       24  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       23  __mmap
       20  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice
       18  __aarch64_ldset8_acq_rel

## pasta-2464ece#: 1714 samples

top 25 kernel symbols (inclusive samples):
     1176  el0t_64_sync
     1176  el0t_64_sync_handler
     1170  el0_svc
     1122  do_el0_svc
     1119  el0_svc_common.constprop.0
     1031  invoke_syscall
      326  __arm64_sys_epoll_pwait
      320  do_epoll_pwait.part.0
      308  do_epoll_wait
      216  schedule_hrtimeout_range
      213  schedule_hrtimeout_range_clock
      150  __arm64_sys_openat
      145  do_sys_openat2
      136  __arm64_sys_read
      133  ksys_read
      131  schedule
      130  __schedule
      128  finish_task_switch.isra.0
      113  do_file_open
      113  _raw_spin_unlock_irqrestore
      113  do_writev
      113  __arm64_sys_writev
      110  path_openat
      108  vfs_writev
      104  do_iter_readv_writev
top 25 user symbols (inclusive samples):
     1714  _start
     1714  [unknown]
     1714  __libc_start_main
     1681  main
      398  epoll_pwait
      304  pasta_netns_quit_timer_handler
      262  udp_tap_handler
      205  openat64
      179  tap6_handler.part.0.isra.0
      172  tap_handler
      170  read
      169  udp_flow_new
      167  tap4_handler.part.0.isra.0
      117  tap_send_frames
      115  writev
      103  tap_handler_pasta
       86  flowside_sock_l4
       84  flow_defer_handler
       84  sock_l4_
       71  __sendmmsg
       55  __socket
       51  tap_send_single
       48  flow_log__
       44  udp_buf_sock_to_tap
       38  arp

## ps: 1631 samples

top 25 kernel symbols (inclusive samples):
     1275  el0t_64_sync
     1275  el0t_64_sync_handler
     1242  el0_svc
     1213  do_el0_svc
     1213  el0_svc_common.constprop.0
     1129  invoke_syscall
      661  __arm64_sys_read
      661  ksys_read
      659  vfs_read
      535  seq_read
      532  seq_read_iter
      519  proc_single_show
      420  proc_pid_status
      326  _raw_spin_unlock_irqrestore
      313  task_mem
      234  do_sys_openat2
      233  __arm64_sys_openat
      220  do_file_open
      219  path_openat
      107  access_remote_vm
       87  lookup_fast
       85  __access_remote_vm
       83  __do_sys_newfstatat
       83  __arm64_sys_newfstatat
       81  vfs_fstatat
top 25 user symbols (inclusive samples):
     1631  [unknown]
     1629  __libc_start_main
     1531  procps_pids_reap
      684  read
      301  open64
       91  fstatat64
       86  __close
       75  readdir64
       72  getdents64
       61  __isoc23_sscanf
       58  __mbrtowc
       23  __strdup
       22  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       22  malloc
       21  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       15  __snprintf_chk
       11  realloc
       11  opendir
       11  __open64_nocancel
        8  strchr
        6  cfree
        6  procps_pids_unref
        6  _IO_sputbackc
        5  _IO_file_xsputn
        5  _IO_fwrite

## firecracker vCPU threads: 1473 samples

top 25 kernel symbols (inclusive samples):
     1187  el0t_64_sync
     1187  el0t_64_sync_handler
     1152  el0_svc
     1040  do_el0_svc
     1036  el0_svc_common.constprop.0
      697  invoke_syscall
      536  __arm64_sys_ioctl
      457  kvm_vcpu_ioctl
      434  __schedule
      433  kvm_arch_vcpu_ioctl_run
      430  finish_task_switch.isra.0
      422  schedule
      409  handle_exit
      307  kvm_vcpu_halt
      307  kvm_handle_wfx
      307  kvm_vcpu_block
      307  kvm_vcpu_wfi
      246  trace_call_bpf_faultable
      184  syscall_trace_enter
      151  perf_syscall_enter
      143  syscall_trace_exit
      140  perf_call_bpf_enter
      127  perf_syscall_exit
      120  handle_mm_fault
      119  __handle_mm_fault
top 25 user symbols (inclusive samples):
     1473  <std::sys::thread::unix::Thread>::new::thread_start
     1473  [unknown]
     1402  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     1402  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1402  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     1402  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     1402  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     1399  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     1003  ioctl
      486  <vmm::vstate::vcpu::Vcpu>::run
      123  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      115  write
      105  <std::io::stdio::Stdout as core::io::write::Write>::flush
      105  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      103  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      103  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      103  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      103  core::ptr::drop_glue::<core::cell::BorrowRefMut>
      103  <core::cell::Cell<isize>>::get
       91  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
       88  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
       88  std::sys::pal::unix::cvt::<isize>
       88  <std::sys::fd::unix::FileDesc>::write
       88  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
       85  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## pgrep: 1209 samples

top 25 kernel symbols (inclusive samples):
     1002  el0t_64_sync
     1002  el0t_64_sync_handler
     1002  el0_svc
      980  do_el0_svc
      978  el0_svc_common.constprop.0
      905  invoke_syscall
      494  __arm64_sys_read
      493  vfs_read
      493  ksys_read
      404  seq_read
      402  seq_read_iter
      381  proc_single_show
      284  proc_pid_status
      262  __arm64_sys_openat
      262  do_sys_openat2
      242  do_file_open
      240  path_openat
      211  _raw_spin_unlock_irqrestore
      198  task_mem
       87  proc_pid_cmdline_read
       82  lookup_fast
       81  access_remote_vm
       71  __access_remote_vm
       70  proc_tgid_stat
       68  pid_revalidate
top 25 user symbols (inclusive samples):
     1209  [unknown]
     1207  __libc_start_main
     1145  procps_pids_get
      515  read
      339  open64
       85  _IO_file_fopen
       85  _IO_file_open
       70  fstatat64
       60  __close
       51  strncpy
       37  __isoc23_sscanf
       33  readdir64
       33  getdents64
       19  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       16  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       13  __snprintf_chk
        4  _IO_sputbackc
        3  __sprintf_chk
        2  strchrnul
        2  snprintf
        2  __strdup
        2  __kernel_clock_gettime
        1  memcmp
        1  _dl_catch_exception
        1  strnlen

## (udev-worker): 903 samples

top 25 kernel symbols (inclusive samples):
      580  el0t_64_sync
      580  el0t_64_sync_handler
      575  el0_svc
      541  do_el0_svc
      538  el0_svc_common.constprop.0
      409  invoke_syscall
      139  __arm64_sys_openat
      137  do_sys_openat2
      115  do_file_open
      114  path_openat
      105  path_lookupat
       76  syscall_trace_enter
       64  trace_call_bpf_faultable
       61  filename_lookup
       50  syscall_trace_exit
       48  link_path_walk
       37  perf_syscall_enter
       35  __sock_sendmsg
       33  perf_syscall_exit
       33  perf_call_bpf_exit
       33  perf_call_bpf_enter
       30  path_init
       30  ksys_write
       30  __arm64_sys_write
       30  vfs_write
top 25 user symbols (inclusive samples):
      903  __libc_start_main
      903  [unknown]
      154  openat64
       97  open64
       53  __close
       39  __fstat64
       30  write
       28  sendmsg
       26  fstatat64
       23  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       21  rename
       21  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       19  read
       19  statx
       18  _IO_file_write
       18  _IO_fflush
       18  _IO_do_write
       18  _IO_file_sync
       18  access
       18  symlinkat
       17  utimensat
       13  renameat
       12  __fread_chk
       12  readlinkat
       11  malloc

## kworker: orig_write_end_io_work: 731 samples

top 25 kernel symbols (inclusive samples):
      731  ret_from_fork
      731  process_one_work
      731  orig_write_end_io_work
      731  kthread
      731  worker_thread
      679  btrfs_bio_end_io
      673  end_bbio_meta_write
      572  btrfs_meta_folio_clear_writeback
      568  folio_end_writeback
      551  folio_end_writeback_no_dropbehind
      497  _raw_spin_unlock_irqrestore
       77  __folio_end_writeback
       40  bio_put
       40  bio_free
       37  kmem_cache_free
       37  lruvec_stat_mod_folio
       36  btrfs_put_bioc
       25  kfree
       23  mod_node_state
       23  mod_node_page_state
       18  mod_memcg_lruvec_state
       16  mempool_free
       16  mempool_free_slab
       13  __percpu_add_case_64
        9  btrfs_bio_counter_sub
top 25 user symbols (inclusive samples):
