window 20 s, 15590 clones healthy in it (779.5/s), 20001 spawned; 288523 samples at 99 Hz, 255255 not idle = 128.9 cores sampled busy; hoststat: {'span_s': 19.9, 'busy_cores': 171.2, 'guest_share_of_busy': 0.195, 'system_share_of_busy': 0.765}
CPU per start, all processes: 165.38 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| :# | 79.043 | 0.4779 | 1.0 | 0.0 | 0.0 |
| fcvm | 59.308 | 0.3586 | 0.903 | 0.097 | 0.0 |
| firecracker other threads | 10.775 | 0.0652 | 0.915 | 0.085 | 0.0 |
| fc_q0_rootfs | 3.113 | 0.0188 | 0.894 | 0.106 | 0.0 |
| python# | 2.488 | 0.015 | 0.621 | 0.379 | 0.0 |
| firecracker vCPU threads | 2.029 | 0.0123 | 0.919 | 0.081 | 0.0 |
| fcvm-netns | 1.584 | 0.0096 | 0.921 | 0.079 | 0.0 |
| pasta-2464ece# | 1.164 | 0.007 | 0.713 | 0.287 | 0.0 |
| ps | 0.839 | 0.0051 | 0.781 | 0.219 | 0.0 |
| swapper (interrupts on idle CPUs) | 0.793 | 0.0048 | 1.0 | 0.0 | 0.0 |
| (udev-worker) | 0.654 | 0.004 | 0.699 | 0.301 | 0.0 |
| pgrep | 0.614 | 0.0037 | 0.804 | 0.196 | 0.0 |
| fc_api | 0.395 | 0.0024 | 0.703 | 0.297 | 0.0 |
| kworker: simple_end_io_work | 0.323 | 0.002 | 1.0 | 0.0 | 0.0 |
| kworker: (no work function) | 0.31 | 0.0019 | 1.0 | 0.0 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.258 | 0.0016 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_vfree_work | 0.183 | 0.0011 | 1.0 | 0.0 | 0.0 |
| ksoftirqd | 0.143 | 0.0009 | 1.0 | 0.0 | 0.0 |
| tokio-rt-worker | 0.141 | 0.0009 | 0.761 | 0.239 | 0.0 |
| kworker: process_srcu | 0.126 | 0.0008 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.111 | 0.0007 | 0.474 | 0.526 | 0.0 |
| output-writer | 0.093 | 0.0006 | 0.729 | 0.271 | 0.0 |
| snapd | 0.082 | 0.0005 | 0.286 | 0.714 | 0.0 |
| kworker: orig_write_end_io_work | 0.073 | 0.0004 | 1.0 | 0.0 | 0.0 |
| awk | 0.071 | 0.0004 | 0.391 | 0.609 | 0.0 |
| sshd | 0.069 | 0.0004 | 0.598 | 0.402 | 0.0 |
| fc_numa_window | 0.063 | 0.0004 | 0.888 | 0.112 | 0.0 |
| rsync | 0.054 | 0.0003 | 0.771 | 0.229 | 0.0 |
| kworker: mld_ifc_work | 0.047 | 0.0003 | 1.0 | 0.0 | 0.0 |
| bpftrace | 0.046 | 0.0003 | 0.577 | 0.423 | 0.0 |
| :-# | 0.041 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: irqfd_shutdown | 0.037 | 0.0002 | 1.0 | 0.0 | 0.0 |
| btrfs | 0.037 | 0.0002 | 0.789 | 0.211 | 0.0 |
| perf | 0.034 | 0.0002 | 0.981 | 0.019 | 0.0 |
| kworker: btrfs_work_helper | 0.03 | 0.0002 | 1.0 | 0.0 | 0.0 |
| fwupd | 0.029 | 0.0002 | 0.467 | 0.533 | 0.0 |
| kworker: drain_vmap_area_work | 0.027 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.024 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.021 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: pcpu_balance_workfn | 0.016 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.015 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.009 | 0.0001 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.009 | 0.0001 | 1.0 | 0.0 | 0.0 |
| bash | 0.008 | 0.0001 | 0.923 | 0.077 | 0.0 |
| kthreadd | 0.004 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_sched | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.003 | 0.0 | 0.25 | 0.75 | 0.0 |
| kworker: wb_workfn | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| cat | 0.002 | 0.0 | 0.667 | 0.333 | 0.0 |
| head | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rht_deferred_worker | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: __free_bus | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sed | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| kworker: mutex_lock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_lock_irq | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: pci_pme_list_scan | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| irqbalance | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: blk_mq_run_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: bpf_prog_stream_free | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| run-parts | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| find | 0.001 | 0.0 | 0.0 | 1.0 | 0.0 |
| 91-release-upgr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sort | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| stat | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_par_gp_ | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_write_lock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_monitor | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemctl | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irqrestore | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: css_killed_work_fn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khungtaskd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_gp_kthr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: psi_avgs_work | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: lru_add_drain_per_cpu | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| perf-exec | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## :#: 121995 samples

top 25 kernel symbols (inclusive samples):
   121995  el0t_64_sync_handler
   121995  el0_svc
   121995  el0t_64_sync
   121992  do_exit
   121980  do_group_exit
   120379  mmput
   120379  __mmput
   120362  exit_mmap
   119383  get_signal
   119383  exit_to_user_mode_loop
   119383  arch_do_signal_or_restart
   111758  unmap_vmas
   111697  __zap_vma_range
   110780  __tlb_batch_free_encoded_pages
   110762  free_pages_and_swap_cache
   109547  _raw_spin_unlock_irqrestore
   108675  tlb_flush_mmu
    70863  folios_put_refs
     6169  __mmu_notifier_release
     6165  kvm_mmu_notifier_release
     6160  kvm_arch_flush_shadow_all
     6160  kvm_uninit_stage2_mmu
     6160  kvm_free_stage2_pgd
     5894  kvm_stage2_destroy
     5658  kvm_pgtable_stage2_destroy_range
top 25 user symbols (inclusive samples):
       21  [unknown]
        5  <std::sys::thread::unix::Thread>::new::thread_start
        5  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        5  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        5  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        5  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        4  epoll_pwait
        3  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
        3  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        3  <event_manager::epoll::EpollWrapper>::poll
        1  std::sys::backtrace::__rust_begin_short_backtrace::<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>
        1  <std::thread::lifecycle::spawn_unchecked<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  ioctl
        1  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        1  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>

## fcvm: 91537 samples

top 25 kernel symbols (inclusive samples):
    82531  el0t_64_sync_handler
    82531  el0t_64_sync
    73610  el0_svc
    71537  do_el0_svc
    71490  el0_svc_common.constprop.0
    67858  invoke_syscall
    53290  __arm64_sys_ioctl
    49299  userfaultfd_ioctl
    47767  mfill_atomic_copy
    46047  __mfill_atomic_pte
    38879  _raw_spin_unlock_irqrestore
    35313  mfill_atomic_install_pte
    34855  folio_add_lru_vma
    34688  folio_add_lru
    34681  __folio_batch_add_and_move
     8860  do_mem_abort
     8841  do_page_fault
     8644  handle_mm_fault
     8579  __handle_mm_fault
     7320  el0_da
     6470  anon_alloc_folio
     5966  alloc_pages_mpol
     5905  __alloc_frozen_pages_noprof
     5866  vma_alloc_folio_noprof
     5824  folio_alloc_mpol_noprof
top 25 user symbols (inclusive samples):
    91170  [unknown]
    61512  <std::sys::thread::unix::Thread>::new::thread_start
    61503  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    61503  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    61503  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    61503  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    57622  ioctl
    47518  fcvm::uffd::prefetch::populate_chunk_counted
    47386  <std::thread::lifecycle::spawn_unchecked<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    47384  std::sys::backtrace::__rust_begin_short_backtrace::<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>
    25089  _start
    25057  __libc_start_main
    24934  main
    24917  std::rt::lang_start_internal
    24910  std::rt::lang_start_internal::{closure#0}
    24910  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    24910  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    24910  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    24742  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    24736  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    24584  fcvm::main
    16839  fcvm::run::{closure#0}
    15071  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    15053  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    14801  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}

## firecracker other threads: 16630 samples

top 25 kernel symbols (inclusive samples):
    15180  el0t_64_sync_handler
    15180  el0t_64_sync
     7909  do_mem_abort
     7902  do_page_fault
     7791  el0_da
     7782  handle_mm_fault
     7765  __handle_mm_fault
     7181  el0_svc
     6936  do_el0_svc
     6934  el0_svc_common.constprop.0
     6835  do_wp_page
     6420  invoke_syscall
     6408  ptep_clear_flush
     1383  _raw_spin_unlock_irqrestore
     1093  __arm64_sys_ioctl
     1045  do_translation_fault
      733  do_execveat_common.isra.0
      733  __arm64_sys_execve
      733  bprm_execve
      731  load_elf_binary
      679  ksys_dup3
      679  __arm64_sys_dup3
      655  __arm64_sys_seccomp
      653  do_seccomp
      650  bpf_prog_create_from_user
top 25 user symbols (inclusive samples):
    15863  [unknown]
    12952  _start
    12929  __libc_start_main
    12832  main
    12714  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    12698  firecracker::main
    11141  firecracker::api_server_adapter::run_with_api
     8065  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     6566  vmm::builder::build_microvm_from_snapshot
     4172  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     2656  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     1590  ioctl
     1215  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
     1045  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      997  <vmm::devices::virtio::net::device::Net>::new_inherited
      985  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      753  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx
      733  execve
      722  syscall
      708  vmm::seccomp::apply_filter_to_process
      686  firecracker::resize_fdtable
      685  __dup2
      653  bitcode::serde::de::inner::deserialize::<vmm::snapshot::Snapshot<vmm::persist::MicrovmState>>
      590  <vmm::devices::virtio::net::device::Net>::process_tx
      480  <event_manager::epoll::EpollWrapper>::poll

## fc_q0_rootfs: 4804 samples

top 25 kernel symbols (inclusive samples):
     4292  el0t_64_sync_handler
     4292  el0t_64_sync
     4149  el0_svc
     4029  do_el0_svc
     4028  el0_svc_common.constprop.0
     3966  invoke_syscall
     3696  __arm64_sys_read
     3689  ksys_read
     3663  vfs_read
     3613  btrfs_file_read_iter
     3604  filemap_read
     2140  filemap_get_pages
     1627  page_cache_sync_ra
     1622  force_page_cache_ra
     1594  page_cache_ra_unbounded
     1362  copy_page_to_iter
     1360  __arch_copy_to_user
     1344  do_mem_abort
     1342  do_page_fault
     1332  handle_mm_fault
     1330  __handle_mm_fault
     1270  do_wp_page
     1253  el1h_64_sync_handler
     1253  el1h_64_sync
     1253  el1_abort
top 25 user symbols (inclusive samples):
     4804  <std::sys::thread::unix::Thread>::new::thread_start
     4804  [unknown]
     4740  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     4740  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     4740  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     4740  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     4740  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     4737  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     4492  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     4461  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     3881  read
      114  <event_manager::epoll::EpollWrapper>::poll
      113  llseek
      109  epoll_pwait
       93  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       70  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       62  <vmm_sys_util::linux::eventfd::EventFd>::write
       62  write
       62  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       53  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice
       47  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as vm_memory::guest_memory::GuestMemorySliceIterator<core::option::Option<vm_memory::bitmap::backend::slice::BaseSlice<&vm_memory::bitmap::backend::atomic_bitmap::AtomicBitmap>>>>::stop_on_error
       44  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as core::iter::traits::iterator::Iterator>::next
       40  <vmm::devices::virtio::queue::Queue>::pop_or_enable_notification
       31  <std::sys::pal::unix::stack_overflow::Handler>::new
       31  cfree

## python#: 3840 samples

top 25 kernel symbols (inclusive samples):
     2358  el0t_64_sync_handler
     2358  el0t_64_sync
     2171  el0_svc
     2135  el0_svc_common.constprop.0
     2135  do_el0_svc
     2094  invoke_syscall
      929  filp_close
      928  __arm64_sys_close_range
      847  filp_flush
      449  dnotify_flush
      240  __arm64_sys_execve
      239  do_execveat_common.isra.0
      202  _raw_spin_unlock_irqrestore
      193  __arm64_sys_clone
      192  __do_sys_clone
      190  kernel_clone
      186  __arm64_sys_setsid
      185  ksys_setsid
      184  sched_autogroup_create_attach
      172  el0_da
      172  handle_mm_fault
      171  __handle_mm_fault
      168  do_mem_abort
      166  do_page_fault
      163  do_translation_fault
top 25 user symbols (inclusive samples):
     3832  [unknown]
     3830  _PyEval_EvalFrameDefault
     2118  _PyObject_MakeTpCall
     1955  _PyObject_Call_Prepend
      963  close_range
      240  execve
      235  PyEval_EvalCode
      201  __vfork
      197  PyObject_VectorcallMethod
      196  Py_BytesMain
      195  _PyRun_SimpleFileObject
      195  _PyRun_AnyFileObject
      195  Py_RunMain
      188  _start
      188  __libc_start_main
      188  setsid
      155  _PyObject_CallFunction_SizeT
      131  PyObject_Malloc
      122  PyObject_Vectorcall
      116  open64
      115  _Py_write
      114  write
       90  epoll_pwait
       83  PyBytes_FromStringAndSize
       78  _Py_read

## firecracker vCPU threads: 3132 samples

top 25 kernel symbols (inclusive samples):
     2885  el0t_64_sync_handler
     2885  el0t_64_sync
     2854  el0_svc
     2747  do_el0_svc
     2744  el0_svc_common.constprop.0
     2444  invoke_syscall
     2332  __arm64_sys_ioctl
     2273  kvm_vcpu_ioctl
     2257  __schedule
     2252  finish_task_switch.isra.0
     2248  schedule
     2240  kvm_arch_vcpu_ioctl_run
     1893  handle_exit
     1419  handle_mm_fault
     1418  __handle_mm_fault
     1417  do_anonymous_page
     1400  __get_user_pages
     1400  user_mem_abort
     1400  handle_userfault
     1400  __kvm_faultin_pfn
     1400  kvm_handle_guest_abort
     1400  kvm_follow_pfn
     1400  hva_to_pfn
     1400  get_user_pages_unlocked
      493  kvm_vcpu_block
top 25 user symbols (inclusive samples):
     3132  [unknown]
     3130  <std::sys::thread::unix::Thread>::new::thread_start
     3089  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     3087  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3087  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3087  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     3087  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     3086  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     2719  ioctl
      439  <vmm::vstate::vcpu::Vcpu>::run
      110  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      100  write
       99  <std::io::stdio::Stdout as core::io::write::Write>::flush
       99  <&std::io::stdio::Stdout as core::io::write::Write>::flush
       98  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
       98  core::ptr::drop_glue::<core::cell::BorrowRefMut>
       98  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
       98  <core::cell::Cell<isize>>::get
       98  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
       85  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
       84  std::sys::pal::unix::cvt::<isize>
       84  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
       84  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
       84  <std::sys::fd::unix::FileDesc>::write
       77  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## fcvm-netns: 2444 samples

top 25 kernel symbols (inclusive samples):
     2254  el0t_64_sync_handler
     2254  el0t_64_sync
     2071  el0_svc
     2035  do_el0_svc
     2034  el0_svc_common.constprop.0
     1999  invoke_syscall
     1294  __sock_sendmsg
     1282  __arm64_sys_sendto
     1280  __sys_sendto
     1265  netlink_sendmsg
     1252  netlink_unicast
     1242  netlink_rcv_skb
     1233  rtnetlink_rcv
     1232  rtnetlink_rcv_msg
     1191  netlink_dump
      936  __netlink_dump_start
      579  neigh_dump_info
      560  rtnl_dumpit
      521  mutex_lock
      516  __mutex_lock_slowpath
      377  __mutex_lock.constprop.0
      364  osq_lock
      328  sock_recvmsg
      295  __arm64_sys_recvfrom
      292  __sys_recvfrom
top 25 user symbols (inclusive samples):
     2444  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
     2444  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
     2444  std::rt::lang_start_internal
     2444  fcvm::main
     2444  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
     2444  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
     2444  std::rt::lang_start_internal::{closure#0}
     2444  fcvm::network::netns_agent::main_if_agent
     2444  _start
     2444  fcvm::network::netns_agent::run
     2444  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
     2444  main
     2444  [unknown]
     2444  __libc_start_main
     2439  fcvm::network::netns_agent::serve
     1318  <fcvm::network::rtnl::Rtnl>::dump
     1291  __send
     1277  <fcvm::network::rtnl::Rtnl>::send
     1055  fcvm::network::fingerprint::fingerprint
      925  fcvm::network::netns_agent::reset
      328  <fcvm::network::rtnl::Rtnl>::replies
      307  recv
      202  std::fs::read_to_string::inner
      193  fcvm::network::netns_agent::serve::{closure#5}
      153  <fcvm::network::rtnl::Rtnl>::renew_addresses

## pasta-2464ece#: 1796 samples

top 25 kernel symbols (inclusive samples):
     1276  el0t_64_sync_handler
     1276  el0t_64_sync
     1221  el0_svc
     1161  do_el0_svc
     1159  el0_svc_common.constprop.0
     1078  invoke_syscall
      363  __arm64_sys_epoll_pwait
      361  do_epoll_pwait.part.0
      340  do_epoll_wait
      246  schedule_hrtimeout_range
      245  schedule_hrtimeout_range_clock
      190  __arm64_sys_openat
      186  do_sys_openat2
      161  schedule
      160  __schedule
      156  _raw_spin_unlock_irqrestore
      156  finish_task_switch.isra.0
      138  __arm64_sys_read
      137  ksys_read
      136  do_file_open
      134  path_openat
      112  do_writev
      112  __arm64_sys_writev
      109  vfs_writev
      103  do_iter_readv_writev
top 25 user symbols (inclusive samples):
     1796  _start
     1796  [unknown]
     1796  __libc_start_main
     1744  main
      451  epoll_pwait
      368  pasta_netns_quit_timer_handler
      266  udp_tap_handler
      246  openat64
      188  udp_flow_new
      179  tap_handler
      175  read
      171  tap4_handler.part.0.isra.0
      166  tap6_handler.part.0.isra.0
      118  tap_send_frames
      117  writev
      105  flowside_sock_l4
       86  tap_handler_pasta
       72  flow_defer_handler
       69  sock_l4_
       58  __sendmmsg
       50  __socket
       42  epoll_ctl
       39  flow_log__
       35  tap_send_single
       32  udp_flow_close.part.0

## ps: 1295 samples

top 25 kernel symbols (inclusive samples):
     1011  el0t_64_sync_handler
     1011  el0t_64_sync
      980  el0_svc
      962  do_el0_svc
      961  el0_svc_common.constprop.0
      889  invoke_syscall
      514  __arm64_sys_read
      514  ksys_read
      514  vfs_read
      417  seq_read
      415  seq_read_iter
      401  proc_single_show
      298  proc_pid_status
      215  _raw_spin_unlock_irqrestore
      198  __arm64_sys_openat
      197  do_sys_openat2
      191  task_mem
      188  path_openat
      188  do_file_open
       83  access_remote_vm
       75  lookup_fast
       68  __access_remote_vm
       67  proc_tgid_stat
       67  do_task_stat
       65  seq_put_decimal_ull_width
top 25 user symbols (inclusive samples):
     1295  [unknown]
     1294  __libc_start_main
     1236  procps_pids_reap
      543  read
      231  open64
       68  fstatat64
       63  readdir64
       62  getdents64
       59  __close
       57  __isoc23_sscanf
       39  __mbrtowc
       25  opendir
       25  __open64_nocancel
       20  malloc
       20  __strdup
       15  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       13  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
        9  __snprintf_chk
        5  realloc
        5  _IO_sputbackc
        5  strchr
        4  __close_nocancel
        4  memcmp
        4  _IO_fwrite
        4  _IO_file_xsputn
