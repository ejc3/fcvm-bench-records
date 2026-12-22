window 20 s, 14508 clones healthy in it (725.4/s), 17000 spawned; 298793 samples at 99 Hz, 269041 not idle = 135.9 cores sampled busy; hoststat: {'span_s': 19.7, 'busy_cores': 174.5, 'guest_share_of_busy': 0.161, 'system_share_of_busy': 0.802}
CPU per start, all processes: 187.32 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| :# | 90.981 | 0.4857 | 1.0 | 0.0 | 0.0 |
| fcvm | 67.185 | 0.3587 | 0.912 | 0.088 | 0.0 |
| firecracker other threads | 11.525 | 0.0615 | 0.915 | 0.085 | 0.0 |
| fc_q0_rootfs | 3.128 | 0.0167 | 0.886 | 0.114 | 0.0 |
| python# | 2.949 | 0.0157 | 0.621 | 0.379 | 0.0 |
| firecracker vCPU threads | 2.371 | 0.0127 | 0.911 | 0.089 | 0.0 |
| fcvm-netns | 1.624 | 0.0087 | 0.92 | 0.08 | 0.0 |
| pasta-2464ece# | 1.215 | 0.0065 | 0.699 | 0.301 | 0.0 |
| pgrep | 1.006 | 0.0054 | 0.828 | 0.172 | 0.0 |
| swapper (interrupts on idle CPUs) | 0.805 | 0.0043 | 1.0 | 0.0 | 0.0 |
| ps | 0.751 | 0.004 | 0.771 | 0.229 | 0.0 |
| (udev-worker) | 0.586 | 0.0031 | 0.638 | 0.362 | 0.0 |
| fc_api | 0.418 | 0.0022 | 0.749 | 0.251 | 0.0 |
| kworker: simple_end_io_work | 0.338 | 0.0018 | 1.0 | 0.0 | 0.0 |
| kworker: (no work function) | 0.329 | 0.0018 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_vfree_work | 0.308 | 0.0016 | 1.0 | 0.0 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.266 | 0.0014 | 1.0 | 0.0 | 0.0 |
| ksoftirqd | 0.173 | 0.0009 | 1.0 | 0.0 | 0.0 |
| tokio-rt-worker | 0.149 | 0.0008 | 0.808 | 0.192 | 0.0 |
| kworker: process_srcu | 0.13 | 0.0007 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.109 | 0.0006 | 0.506 | 0.494 | 0.0 |
| output-writer | 0.088 | 0.0005 | 0.717 | 0.283 | 0.0 |
| fc_numa_window | 0.081 | 0.0004 | 0.879 | 0.121 | 0.0 |
| snapd | 0.075 | 0.0004 | 0.185 | 0.815 | 0.0 |
| :-# | 0.072 | 0.0004 | 1.0 | 0.0 | 0.0 |
| kworker: orig_write_end_io_work | 0.06 | 0.0003 | 1.0 | 0.0 | 0.0 |
| btrfs | 0.058 | 0.0003 | 0.783 | 0.217 | 0.0 |
| bpftrace | 0.052 | 0.0003 | 0.493 | 0.507 | 0.0 |
| kswapd# | 0.05 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: mld_ifc_work | 0.047 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_work_helper | 0.046 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: irqfd_shutdown | 0.042 | 0.0002 | 1.0 | 0.0 | 0.0 |
| awk | 0.04 | 0.0002 | 0.404 | 0.596 | 0.0 |
| kcompactd# | 0.031 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: drain_vmap_area_work | 0.026 | 0.0001 | 1.0 | 0.0 | 0.0 |
| perf | 0.02 | 0.0001 | 0.931 | 0.069 | 0.0 |
| kworker: wake_up_process | 0.019 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.015 | 0.0001 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.013 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.013 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wb_workfn | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: pcpu_balance_workfn | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| bash | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kthreadd | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_preempt_reclaim_metadata_space | 0.01 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.008 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: ext4_end_io_rsv_work | 0.007 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_monitor | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.002 | 0.0 | 0.333 | 0.667 | 0.0 |
| kworker: mutex_lock | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_sched | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: lru_add_drain_per_cpu | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| btrfs-transacti | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_unlock | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_put_bioc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| tr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_dequeue | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: rcu_cblist_init | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mld_in_v1_mode | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| findmnt | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemctl | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| jbd2/nvme3n1p1- | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_par_gp_ | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| perf-exec | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## :#: 130675 samples

top 25 kernel symbols (inclusive samples):
   130675  el0_svc
   130675  el0t_64_sync
   130675  el0t_64_sync_handler
   130667  do_exit
   130658  do_group_exit
   129024  mmput
   129023  __mmput
   129006  exit_mmap
   128177  get_signal
   128177  exit_to_user_mode_loop
   128177  arch_do_signal_or_restart
   120496  unmap_vmas
   120433  __zap_vma_range
   120186  __tlb_batch_free_encoded_pages
   120175  free_pages_and_swap_cache
   119063  _raw_spin_unlock_irqrestore
   117771  tlb_flush_mmu
    81831  folios_put_refs
     5812  __mmu_notifier_release
     5807  kvm_mmu_notifier_release
     5806  kvm_arch_flush_shadow_all
     5806  kvm_uninit_stage2_mmu
     5805  kvm_free_stage2_pgd
     5541  kvm_stage2_destroy
     5379  kvm_pgtable_stage2_destroy_range
top 25 user symbols (inclusive samples):
       24  [unknown]
        6  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        6  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        6  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        6  <std::sys::thread::unix::Thread>::new::thread_start
        6  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        2  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  syscall
        2  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        2  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
        2  ioctl
        2  <std::thread::lifecycle::spawn_unchecked<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  epoll_pwait
        2  std::sys::backtrace::__rust_begin_short_backtrace::<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>

## fcvm: 96497 samples

top 25 kernel symbols (inclusive samples):
    87930  el0t_64_sync
    87930  el0t_64_sync_handler
    80911  el0_svc
    78740  do_el0_svc
    78712  el0_svc_common.constprop.0
    74920  invoke_syscall
    58197  __arm64_sys_ioctl
    53825  userfaultfd_ioctl
    52282  mfill_atomic_copy
    50553  __mfill_atomic_pte
    45267  _raw_spin_unlock_irqrestore
    38502  mfill_atomic_install_pte
    38251  folio_add_lru_vma
    38082  folio_add_lru
    38059  __folio_batch_add_and_move
     7789  anon_alloc_folio
     7224  alloc_pages_mpol
     7154  __alloc_frozen_pages_noprof
     7099  vma_alloc_folio_noprof
     7055  folio_alloc_mpol_noprof
     6971  do_mem_abort
     6957  do_page_fault
     6824  handle_mm_fault
     6765  __handle_mm_fault
     5873  get_page_from_freelist
top 25 user symbols (inclusive samples):
    94782  [unknown]
    66481  <std::sys::thread::unix::Thread>::new::thread_start
    66451  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    66450  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    66450  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    66450  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    62900  ioctl
    51640  fcvm::uffd::prefetch::populate_chunk_counted
    51499  <std::thread::lifecycle::spawn_unchecked<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    51499  std::sys::backtrace::__rust_begin_short_backtrace::<<fcvm::uffd::server::ReplayPool>::start::{closure#0}, ()>
    24852  _start
    24826  __libc_start_main
    24744  main
    24725  std::rt::lang_start_internal
    24721  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    24721  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    24721  std::rt::lang_start_internal::{closure#0}
    24721  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    24575  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    24569  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    24461  fcvm::main
    17335  fcvm::run::{closure#0}
    15835  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    15794  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    15599  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}

## firecracker other threads: 16553 samples

top 25 kernel symbols (inclusive samples):
    15117  el0t_64_sync
    15117  el0t_64_sync_handler
     7540  el0_svc
     7460  do_mem_abort
     7450  do_page_fault
     7385  el0_da
     7328  handle_mm_fault
     7303  __handle_mm_fault
     7293  do_el0_svc
     7285  el0_svc_common.constprop.0
     6754  invoke_syscall
     6205  do_wp_page
     5639  ptep_clear_flush
     1882  _raw_spin_unlock_irqrestore
     1229  do_translation_fault
     1113  __arm64_sys_ioctl
      914  folio_add_lru
      909  folio_add_lru_vma
      905  __folio_batch_add_and_move
      861  __arm64_sys_dup3
      861  ksys_dup3
      815  __alloc_frozen_pages_noprof
      811  alloc_pages_mpol
      798  do_anonymous_page
      754  __arm64_sys_execve
top 25 user symbols (inclusive samples):
    15783  [unknown]
    12760  _start
    12742  __libc_start_main
    12656  main
    12546  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    12521  firecracker::main
    10706  firecracker::api_server_adapter::run_with_api
     7717  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
     6212  vmm::builder::build_microvm_from_snapshot
     3855  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     2639  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     1638  ioctl
     1215  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
     1102  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      975  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      964  <vmm::devices::virtio::net::device::Net>::new_inherited
      868  firecracker::resize_fdtable
      866  __dup2
      800  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx
      753  syscall
      749  execve
      745  vmm::seccomp::apply_filter_to_process
      620  bitcode::serde::de::inner::deserialize::<vmm::snapshot::Snapshot<vmm::persist::MicrovmState>>
      618  <vmm::devices::virtio::net::device::Net>::process_tx
      486  <vmm::arch::aarch64::vm::KvmVm>::restore_state

## fc_q0_rootfs: 4493 samples

top 25 kernel symbols (inclusive samples):
     3974  el0t_64_sync
     3974  el0t_64_sync_handler
     3819  el0_svc
     3711  do_el0_svc
     3709  el0_svc_common.constprop.0
     3642  invoke_syscall
     3359  __arm64_sys_read
     3356  ksys_read
     3333  vfs_read
     3279  btrfs_file_read_iter
     3269  filemap_read
     2312  filemap_get_pages
     1845  page_cache_sync_ra
     1842  force_page_cache_ra
     1806  page_cache_ra_unbounded
     1062  read_pages
      919  do_mem_abort
      917  do_page_fault
      904  handle_mm_fault
      903  __handle_mm_fault
      887  copy_page_to_iter
      886  __arch_copy_to_user
      877  btrfs_readahead
      833  do_wp_page
      812  el1h_64_sync_handler
top 25 user symbols (inclusive samples):
     4493  <std::sys::thread::unix::Thread>::new::thread_start
     4493  [unknown]
     4421  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     4420  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     4420  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     4420  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     4420  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     4413  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     4150  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     4105  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     3537  read
      130  llseek
      119  <event_manager::epoll::EpollWrapper>::poll
      110  epoll_pwait
       99  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       73  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       58  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice
       56  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       54  <vmm_sys_util::linux::eventfd::EventFd>::write
       53  write
       53  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as core::iter::traits::iterator::Iterator>::next
       51  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as vm_memory::guest_memory::GuestMemorySliceIterator<core::option::Option<vm_memory::bitmap::backend::slice::BaseSlice<&vm_memory::bitmap::backend::atomic_bitmap::AtomicBitmap>>>>::stop_on_error
       43  <std::sys::pal::unix::stack_overflow::Handler>::new
       43  cfree
       42  <vmm::devices::virtio::queue::Queue>::pop_or_enable_notification

## python#: 4236 samples

top 25 kernel symbols (inclusive samples):
     2608  el0t_64_sync
     2608  el0t_64_sync_handler
     2463  el0_svc
     2419  do_el0_svc
     2419  el0_svc_common.constprop.0
     2379  invoke_syscall
     1256  filp_close
     1254  __arm64_sys_close_range
     1141  filp_flush
      647  dnotify_flush
      245  _raw_spin_unlock_irqrestore
      222  __do_sys_clone
      222  __arm64_sys_clone
      222  kernel_clone
      178  copy_process
      177  __arm64_sys_execve
      176  do_execveat_common.isra.0
      170  __arm64_sys_write
      169  ext4_file_write_iter
      169  vfs_write
      169  ksys_write
      168  ext4_buffered_write_iter
      153  generic_perform_write
      148  ext4_da_write_begin
      147  handle_mm_fault
top 25 user symbols (inclusive samples):
     4232  [unknown]
     4224  _PyEval_EvalFrameDefault
     2303  _PyObject_MakeTpCall
     2209  _PyObject_Call_Prepend
     1319  close_range
      345  PyEval_EvalCode
      345  _PyRun_SimpleFileObject
      302  __libc_start_main
      302  Py_BytesMain
      302  _PyRun_AnyFileObject
      302  _start
      302  Py_RunMain
      246  PyObject_VectorcallMethod
      229  __vfork
      177  execve
      174  _Py_write
      172  write
      139  setsid
      133  PyObject_Malloc
      112  PyObject_Vectorcall
      111  epoll_pwait
      103  _PyObject_CallFunction_SizeT
       74  PyObject_CallOneArg
       74  malloc
       73  open64

## firecracker vCPU threads: 3405 samples

top 25 kernel symbols (inclusive samples):
     3113  el0t_64_sync
     3113  el0t_64_sync_handler
     3060  el0_svc
     2938  do_el0_svc
     2936  el0_svc_common.constprop.0
     2671  invoke_syscall
     2552  __arm64_sys_ioctl
     2490  kvm_vcpu_ioctl
     2461  __schedule
     2457  finish_task_switch.isra.0
     2453  schedule
     2451  kvm_arch_vcpu_ioctl_run
     2145  handle_exit
     1708  handle_mm_fault
     1706  __handle_mm_fault
     1704  do_anonymous_page
     1680  user_mem_abort
     1680  kvm_handle_guest_abort
     1679  kvm_follow_pfn
     1679  __get_user_pages
     1679  hva_to_pfn
     1679  __kvm_faultin_pfn
     1679  handle_userfault
     1679  get_user_pages_unlocked
      465  kvm_vcpu_wfi
top 25 user symbols (inclusive samples):
     3405  <std::sys::thread::unix::Thread>::new::thread_start
     3405  [unknown]
     3358  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     3357  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3357  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     3357  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     3357  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     3355  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     2932  ioctl
      493  <vmm::vstate::vcpu::Vcpu>::run
      134  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      121  <std::io::stdio::Stdout as core::io::write::Write>::flush
      121  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      118  <core::cell::Cell<isize>>::get
      118  core::ptr::drop_glue::<core::cell::BorrowRefMut>
      118  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      118  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      118  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      109  write
       93  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
       92  std::sys::pal::unix::cvt::<isize>
       92  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
       92  <std::sys::fd::unix::FileDesc>::write
       92  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
       64  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## fcvm-netns: 2333 samples

top 25 kernel symbols (inclusive samples):
     2149  el0t_64_sync
     2149  el0t_64_sync_handler
     2132  el0_svc
     2103  do_el0_svc
     2102  el0_svc_common.constprop.0
     2074  invoke_syscall
     1337  __sock_sendmsg
     1334  __arm64_sys_sendto
     1331  __sys_sendto
     1316  netlink_sendmsg
     1307  netlink_unicast
     1300  netlink_dump
     1297  netlink_rcv_skb
     1274  rtnetlink_rcv_msg
     1274  rtnetlink_rcv
      990  __netlink_dump_start
      662  rtnl_dumpit
      656  mutex_lock
      653  __mutex_lock_slowpath
      560  neigh_dump_info
      508  __mutex_lock.constprop.0
      477  osq_lock
      389  sock_recvmsg
      357  __arm64_sys_recvfrom
      354  __sys_recvfrom
top 25 user symbols (inclusive samples):
     2333  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
     2333  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
     2333  _start
     2333  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
     2333  main
     2333  fcvm::network::netns_agent::run
     2333  std::rt::lang_start_internal
     2333  __libc_start_main
     2333  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
     2333  std::rt::lang_start_internal::{closure#0}
     2333  [unknown]
     2333  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
     2333  fcvm::network::netns_agent::main_if_agent
     2333  fcvm::main
     2332  fcvm::network::netns_agent::serve
     1450  <fcvm::network::rtnl::Rtnl>::dump
     1346  __send
     1329  <fcvm::network::rtnl::Rtnl>::send
     1134  fcvm::network::fingerprint::fingerprint
      933  fcvm::network::netns_agent::reset
      399  <fcvm::network::rtnl::Rtnl>::replies
      367  recv
      177  std::fs::read_to_string::inner
      158  <fcvm::network::rtnl::Rtnl>::renew_addresses
      120  fcvm::network::sock_destroy::destroy_tcp_sockets

## pasta-2464ece#: 1745 samples

top 25 kernel symbols (inclusive samples):
     1218  el0t_64_sync
     1218  el0t_64_sync_handler
     1213  el0_svc
     1161  do_el0_svc
     1160  el0_svc_common.constprop.0
     1065  invoke_syscall
      361  __arm64_sys_epoll_pwait
      353  do_epoll_pwait.part.0
      334  do_epoll_wait
      258  schedule_hrtimeout_range
      251  schedule_hrtimeout_range_clock
      176  __arm64_sys_openat
      175  do_sys_openat2
      157  schedule
      157  __schedule
      154  finish_task_switch.isra.0
      151  _raw_spin_unlock_irqrestore
      150  __arm64_sys_read
      148  ksys_read
      139  do_file_open
      138  path_openat
      107  do_writev
      107  __arm64_sys_writev
      106  path_lookupat
      102  vfs_read
top 25 user symbols (inclusive samples):
     1745  __libc_start_main
     1745  [unknown]
     1745  _start
     1705  main
      432  epoll_pwait
      361  pasta_netns_quit_timer_handler
      225  openat64
      213  udp_tap_handler
      196  read
      150  tap_handler
      146  tap4_handler.part.0.isra.0
      136  udp_flow_new
      135  tap6_handler.part.0.isra.0
      119  tap_send_frames
      115  writev
      107  tap_handler_pasta
       70  flowside_sock_l4
       68  sock_l4_
       66  flow_defer_handler
       58  __sendmmsg
       51  __socket
       40  epoll_ctl
       39  tap_add_packet
       37  conf_accept
       35  tap_send_single

## pgrep: 1445 samples

top 25 kernel symbols (inclusive samples):
     1195  el0t_64_sync
     1195  el0t_64_sync_handler
     1194  el0_svc
     1158  do_el0_svc
     1156  el0_svc_common.constprop.0
     1086  invoke_syscall
      608  __arm64_sys_read
      607  ksys_read
      605  vfs_read
      477  seq_read
      472  seq_read_iter
      458  proc_single_show
      340  proc_pid_status
      303  __arm64_sys_openat
      301  do_sys_openat2
      283  do_file_open
      281  path_openat
      249  _raw_spin_unlock_irqrestore
      248  task_mem
      119  proc_pid_cmdline_read
      117  access_remote_vm
      104  __access_remote_vm
       99  lookup_fast
       95  proc_tgid_stat
       84  pid_revalidate
top 25 user symbols (inclusive samples):
     1445  [unknown]
     1444  __libc_start_main
     1375  procps_pids_get
      637  read
      383  open64
       91  _IO_file_fopen
       90  _IO_file_open
       85  fstatat64
       71  __close
       51  __isoc23_sscanf
       46  strncpy
       44  readdir64
       41  getdents64
       18  bpf_prog_dd202a9f4b8a9666_tracepoint_syscalls_sys_enter_unlinkat_tracepoint_syscalls_sys_enter_openat_tracepoint_syscalls_sys_enter_mkdi_ca336983000a907e
       11  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5
       11  __snprintf_chk
        7  strchr
        5  __strdup
        5  regexec
        2  _IO_sputbackc
        2  __kernel_clock_gettime
        2  memcmp
        2  malloc
        1  __isoc23_strtol@plt
        1  snprintf
