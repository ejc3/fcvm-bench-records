window 20 s, 12907 clones healthy in it (645.4/s), 16953 spawned; 290418 samples at 99 Hz, 260979 not idle = 131.8 cores sampled busy; hoststat: {'span_s': 19.8, 'busy_cores': 172.4, 'guest_share_of_busy': 0.233, 'system_share_of_busy': 0.718}
CPU per start, all processes: 204.24 ms

| group | CPU-ms per start | share of busy | kernel | user | guest |
|---|---|---|---|---|---|
| fcvm | 78.46 | 0.3842 | 0.925 | 0.075 | 0.0 |
| :# | 59.261 | 0.2901 | 1.0 | 0.0 | 0.0 |
| firecracker other threads | 18.962 | 0.0928 | 0.952 | 0.048 | 0.0 |
| tokio-rt-worker | 12.767 | 0.0625 | 0.831 | 0.169 | 0.0 |
| python# | 8.292 | 0.0406 | 0.893 | 0.107 | 0.0 |
| :-# | 7.852 | 0.0384 | 1.0 | 0.0 | 0.0 |
| fcvm-netns | 5.128 | 0.0251 | 0.969 | 0.031 | 0.0 |
| fc_q0_rootfs | 3.395 | 0.0166 | 0.906 | 0.094 | 0.0 |
| firecracker vCPU threads | 1.683 | 0.0082 | 0.891 | 0.109 | 0.0 |
| pasta-2464ece# | 1.336 | 0.0065 | 0.697 | 0.303 | 0.0 |
| pgrep | 0.973 | 0.0048 | 0.832 | 0.168 | 0.0 |
| kworker: bpf_prog_free_deferred | 0.855 | 0.0042 | 1.0 | 0.0 | 0.0 |
| ps | 0.855 | 0.0042 | 0.769 | 0.231 | 0.0 |
| swapper (interrupts on idle CPUs) | 0.809 | 0.004 | 1.0 | 0.0 | 0.0 |
| (udev-worker) | 0.599 | 0.0029 | 0.673 | 0.327 | 0.0 |
| kthreadd | 0.463 | 0.0023 | 0.998 | 0.002 | 0.0 |
| fc_api | 0.439 | 0.0021 | 0.729 | 0.271 | 0.0 |
| kworker: (no work function) | 0.311 | 0.0015 | 1.0 | 0.0 | 0.0 |
| kworker: simple_end_io_work | 0.285 | 0.0014 | 1.0 | 0.0 | 0.0 |
| kworker: delayed_vfree_work | 0.183 | 0.0009 | 1.0 | 0.0 | 0.0 |
| systemd-udevd | 0.139 | 0.0007 | 0.584 | 0.416 | 0.0 |
| ksoftirqd | 0.103 | 0.0005 | 1.0 | 0.0 | 0.0 |
| migration/# | 0.09 | 0.0004 | 1.0 | 0.0 | 0.0 |
| kworker: process_srcu | 0.088 | 0.0004 | 1.0 | 0.0 | 0.0 |
| sshd | 0.074 | 0.0004 | 0.568 | 0.432 | 0.0 |
| bash | 0.074 | 0.0004 | 1.0 | 0.0 | 0.0 |
| snapd | 0.071 | 0.0003 | 0.308 | 0.692 | 0.0 |
| kworker: mmput_async_fn | 0.063 | 0.0003 | 1.0 | 0.0 | 0.0 |
| kworker: mld_ifc_work | 0.056 | 0.0003 | 1.0 | 0.0 | 0.0 |
| awk | 0.056 | 0.0003 | 0.211 | 0.789 | 0.0 |
| btrfs | 0.056 | 0.0003 | 0.859 | 0.141 | 0.0 |
| rsync | 0.054 | 0.0003 | 0.696 | 0.304 | 0.0 |
| kworker: btrfs_work_helper | 0.05 | 0.0002 | 1.0 | 0.0 | 0.0 |
| fc_numa_window | 0.049 | 0.0002 | 0.952 | 0.048 | 0.0 |
| bpftrace | 0.048 | 0.0002 | 0.541 | 0.459 | 0.0 |
| kworker: orig_write_end_io_work | 0.046 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: irqfd_shutdown | 0.033 | 0.0002 | 1.0 | 0.0 | 0.0 |
| kworker: drain_vmap_area_work | 0.023 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: srcu_invoke_callbacks | 0.02 | 0.0001 | 1.0 | 0.0 | 0.0 |
| perf | 0.02 | 0.0001 | 0.88 | 0.12 | 0.0 |
| kworker: pcpu_balance_workfn | 0.02 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: clone_write_end_io_work | 0.012 | 0.0001 | 1.0 | 0.0 | 0.0 |
| kworker: wake_up_process | 0.01 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: kfree_rcu_work | 0.01 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: _raw_spin_unlock_irq | 0.006 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: btrfs_preempt_reclaim_metadata_space | 0.004 | 0.0 | 1.0 | 0.0 | 0.0 |
| sed | 0.003 | 0.0 | 0.75 | 0.25 | 0.0 |
| kworker: kfree_rcu_monitor | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: check_lifetime | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_par_gp_ | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| grep | 0.003 | 0.0 | 0.25 | 0.75 | 0.0 |
| release-upgrade | 0.003 | 0.0 | 1.0 | 0.0 | 0.0 |
| btrfs-cleaner | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: vmstat_update | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| run-parts | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_sched | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: flush_memcg_stats_dwork | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_connector_destroy_workfn | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: fsnotify_mark_destroy_workfn | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mutex_lock | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wq_barrier_func | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemd | 0.002 | 0.0 | 0.5 | 0.5 | 0.0 |
| 00-header | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| 50-landscape-sy | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| 97-overlayroot | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| date | 0.002 | 0.0 | 1.0 | 0.0 | 0.0 |
| head | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: pci_pme_list_scan | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| rcu_exp_gp_kthr | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| systemctl | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| touch | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| chown | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sh | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| uname | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| find | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| cat | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 50-motd-news | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 85-fwupd | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 90-updates-avai | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| 92-unattended-u | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sort | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| update-motd-fsc | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| stat | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| sleep | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| findmnt | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| cut | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| ssm-agent-worke | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: mld_in_v1_mode | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| khugepaged | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| kworker: wb_workfn | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |
| perf-exec | 0.001 | 0.0 | 1.0 | 0.0 | 0.0 |

## fcvm: 100256 samples

top 25 kernel symbols (inclusive samples):
    92519  el0t_64_sync
    92519  el0t_64_sync_handler
    81854  el0_svc
    80463  do_el0_svc
    80423  el0_svc_common.constprop.0
    77593  invoke_syscall
    28680  queued_spin_lock_slowpath
    28235  _raw_read_lock
    28233  queued_read_lock_slowpath
    27664  __arm64_sys_wait4
    27663  kernel_wait4
    27661  __do_sys_wait4
    27650  do_wait
    27647  __do_wait
    25425  __arm64_sys_ioctl
    24946  userfaultfd_ioctl
    24072  mfill_atomic_copy
    22608  __mfill_atomic_pte
    15290  _raw_write_unlock_irq
    13908  _raw_spin_unlock_irqrestore
    13446  mfill_atomic_install_pte
    12418  folio_add_lru_vma
    12222  folio_add_lru
    12208  __folio_batch_add_and_move
    10616  kernel_clone
top 25 user symbols (inclusive samples):
    97186  [unknown]
    57941  _start
    57922  __libc_start_main
    57802  main
    57790  std::rt::lang_start_internal
    57788  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
    57788  std::rt::lang_start_internal::{closure#0}
    57788  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
    57788  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
    57691  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
    57680  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
    57544  fcvm::main
    50452  fcvm::run::{closure#0}
    49141  fcvm::commands::snapshot::cmd_snapshot::{closure#0}
    49076  fcvm::commands::snapshot::cmd_snapshot_run_attempt::{closure#0}
    48910  fcvm::commands::snapshot::cmd_snapshot_run_inner::{closure#0}
    34948  <std::sys::thread::unix::Thread>::new::thread_start
    34917  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    34914  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    34914  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    34914  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    34216  fcvm::commands::common::restore_from_snapshot::{closure#0}
    33692  std::sys::pal::unix::cvt::<i32>
    30547  <fcvm::firecracker::vm::VmManager>::start::{closure#0}
    28570  ioctl

## :#: 75723 samples

top 25 kernel symbols (inclusive samples):
    75723  el0_svc
    75723  el0t_64_sync_handler
    75723  el0t_64_sync
    66645  do_group_exit
    61769  get_signal
    61769  exit_to_user_mode_loop
    61769  arch_do_signal_or_restart
    53460  do_exit
    47728  mmput
    47726  __mmput
    47716  exit_mmap
    41508  unmap_vmas
    41444  __zap_vma_range
    40041  __tlb_batch_free_encoded_pages
    40030  free_pages_and_swap_cache
    39067  tlb_flush_mmu
    38953  _raw_spin_unlock_irqrestore
    27637  folios_put_refs
    22264  _raw_write_unlock_irq
    13954  do_el0_svc
    13954  invoke_syscall
    13954  el0_svc_common.constprop.0
     9078  __arm64_sys_exit
     4932  __mmu_notifier_release
     4928  kvm_mmu_notifier_release
top 25 user symbols (inclusive samples):
       23  [unknown]
        9  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
        9  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        9  <std::sys::thread::unix::Thread>::new::thread_start
        9  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
        9  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
        5  epoll_pwait
        3  std::sys::backtrace::__rust_begin_short_backtrace::<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>
        3  <std::thread::lifecycle::spawn_unchecked<firecracker::api_server_adapter::run_with_api::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
        2  ioctl
        2  std::sys::backtrace::__rust_begin_short_backtrace::<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>
        2  <std::thread::lifecycle::spawn_unchecked<vmm::vstate::memory::defer_numa_balancing_for::{closure#2}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  syscall
        2  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
        2  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
        2  <event_manager::epoll::EpollWrapper>::poll

## firecracker other threads: 24230 samples

top 25 kernel symbols (inclusive samples):
    23035  el0t_64_sync_handler
    23035  el0t_64_sync
    13368  el0_svc
    13113  do_el0_svc
    13107  el0_svc_common.constprop.0
    12667  invoke_syscall
     9534  do_mem_abort
     9529  do_page_fault
     9487  el0_da
     9447  handle_mm_fault
     9425  __handle_mm_fault
     8858  do_wp_page
     8596  ptep_clear_flush
     5920  __do_sys_clone3
     5920  __arm64_sys_clone3
     5917  kernel_clone
     5732  _raw_write_unlock_irq
     1514  __arm64_sys_seccomp
     1510  do_seccomp
     1509  bpf_prog_create_from_user
     1482  bpf_prepare_filter
     1477  bpf_prog_select_runtime
     1477  bpf_int_jit_compile
     1477  __bpf_prog_select_runtime
     1073  bpf_arch_text_copy
top 25 user symbols (inclusive samples):
    23364  [unknown]
    19884  _start
    19868  __libc_start_main
    19761  main
    19656  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> std::process::ExitCode, std::process::ExitCode>
    19637  firecracker::main
    17362  firecracker::api_server_adapter::run_with_api
    14124  <vmm::rpc_interface::PrebootApiController>::build_microvm_from_requests
    12551  vmm::builder::build_microvm_from_snapshot
     6283  <vmm::device_manager::DeviceManager as vmm::snapshot::persist::Persist>::restore
     6073  <std::sys::thread::unix::Thread>::new
     6048  pthread_create
     2319  <event_manager::manager::EventManager<alloc::sync::Arc<std::sync::poison::mutex::Mutex<dyn event_manager::MutEventSubscriber>>>>::run_with_timeout
     2059  <vmm::arch::aarch64::vm::KvmVm>::start_vcpus
     1986  vmm::vstate::memory::defer_numa_balancing
     1568  syscall
     1547  vmm::seccomp::apply_filter_to_process
     1525  <vmm::devices::virtio::net::device::Net as vmm::snapshot::persist::Persist>::restore
     1360  ioctl
     1354  <vmm::devices::virtio::block::virtio::device::VirtioBlock>::spawn_worker
     1327  <vmm::devices::virtio::net::device::Net>::new_inherited
     1024  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer> as event_manager::MutEventSubscriber>::process
      841  execve
      784  <vmm::devices::virtio::net::device::Net as event_manager::MutEventSubscriber>::process
      780  <vmm::devices::virtio::vsock::device::Vsock<vmm::devices::virtio::vsock::unix::muxer::VsockMuxer>>::process_tx

## tokio-rt-worker: 16313 samples

top 25 kernel symbols (inclusive samples):
    13496  el0t_64_sync_handler
    13496  el0t_64_sync
    10992  el0_svc
    10520  do_el0_svc
    10515  el0_svc_common.constprop.0
    10293  invoke_syscall
     3315  __arm64_sys_ioctl
     3314  btrfs_ioctl
     3308  btrfs_ioctl_snap_create_v2
     3306  btrfs_mksnapshot
     3302  __btrfs_ioctl_snap_create
     3301  btrfs_mksubvol
     3210  btrfs_commit_transaction
     2466  do_mem_abort
     2462  _raw_spin_lock
     2461  do_page_fault
     2387  handle_mm_fault
     2376  __handle_mm_fault
     2248  el0_da
     2132  queued_spin_lock_slowpath
     2028  do_wp_page
     1970  ptep_clear_flush
     1969  __arm64_sys_unlinkat
     1853  filename_unlinkat
     1831  wait_for_commit
top 25 user symbols (inclusive samples):
    16306  [unknown]
    16226  <std::sys::thread::unix::Thread>::new::thread_start
    16032  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
    15974  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
    15974  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    15974  <std::thread::lifecycle::spawn_unchecked<<tokio::runtime::blocking::pool::Spawner>::spawn_thread::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
    15974  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
    15919  std::sys::backtrace::__rust_begin_short_backtrace::<<tokio::runtime::blocking::pool::Spawner>::spawn_thread::{closure#0}, ()>
     9055  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<<tokio::runtime::scheduler::multi_thread::worker::Launch>::launch::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     5495  <tokio::runtime::scheduler::multi_thread::worker::Context>::run_task
     3667  tokio::runtime::task::raw::poll::<fcvm::health::spawn_health_monitor_full::{closure#0}, alloc::sync::Arc<tokio::runtime::scheduler::multi_thread::handle::Handle>>
     3368  fcvm::health::spawn_health_monitor_full::{closure#0}
     3366  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<fcvm::storage::disk::snapshot_subvolume::{closure#0}::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     3346  ioctl
     3095  <tokio::runtime::scheduler::multi_thread::worker::Context>::park_internal
     2664  <tokio::runtime::time::Driver>::park_internal
     2278  <tokio::runtime::io::driver::Driver>::turn
     2014  std::sys::fs::remove_dir_all
     1948  unlinkat
     1909  tokio::runtime::task::raw::poll::<tokio::runtime::blocking::task::BlockingTask<<fcvm::storage::vm_disks::VmDiskStore>::retire::{closure#0}::{closure#0}>, tokio::runtime::blocking::schedule::BlockingSchedule>
     1889  epoll_pwait
     1808  std::sys::fs::unix::remove_dir_impl::remove_dir_all_recursive
     1706  <fcvm::state::manager::StateManager>::load_state::{closure#0}
     1173  std::sys::pal::unix::cvt::<i32>
     1133  fcvm::health::check_health_once::{closure#0}

## python#: 10595 samples

top 25 kernel symbols (inclusive samples):
     9445  el0t_64_sync_handler
     9445  el0t_64_sync
     9315  el0_svc
     9282  do_el0_svc
     9279  el0_svc_common.constprop.0
     9253  invoke_syscall
     4237  _raw_write_unlock_irq
     3871  __arm64_sys_wait4
     3871  __do_sys_wait4
     3871  kernel_wait4
     3868  do_wait
     3867  __do_wait
     3286  queued_spin_lock_slowpath
     3285  _raw_read_lock
     3285  queued_read_lock_slowpath
     2707  __do_sys_clone
     2707  __arm64_sys_clone
     2704  kernel_clone
     1225  __arm64_sys_setsid
      801  __arm64_sys_close_range
      798  filp_close
      706  filp_flush
      582  wait_consider_task
      413  dnotify_flush
      201  __arm64_sys_execve
top 25 user symbols (inclusive samples):
    10569  [unknown]
    10560  _PyEval_EvalFrameDefault
     5326  _PyObject_MakeTpCall
     5255  _PyObject_Call_Prepend
     3878  wait4
     2718  __vfork
     2136  PyEval_EvalCode
     1780  _start
     1780  _PyRun_SimpleFileObject
     1780  Py_RunMain
     1780  Py_BytesMain
     1780  _PyRun_AnyFileObject
     1780  __libc_start_main
     1225  setsid
      845  close_range
      202  execve
      146  PyObject_VectorcallMethod
       99  _Py_write
       98  PyObject_Vectorcall
       98  _PyObject_CallFunction_SizeT
       97  write
       96  PyObject_Malloc
       81  epoll_pwait
       76  malloc
       67  PyObject_Call

## :-#: 10033 samples

top 25 kernel symbols (inclusive samples):
    10033  el0_svc
    10033  el0t_64_sync_handler
    10033  el0t_64_sync
    10030  do_exit
     9972  _raw_write_unlock_irq
     5181  do_group_exit
     5179  get_signal
     5179  exit_to_user_mode_loop
     5179  arch_do_signal_or_restart
     4854  do_el0_svc
     4854  invoke_syscall
     4854  el0_svc_common.constprop.0
     4852  __arm64_sys_exit
      302  el1_interrupt
      302  irq_exit_rcu
      302  __do_softirq
      302  do_softirq_own_stack
      302  handle_softirqs
      302  el1h_64_irq_handler
      302  call_on_irq_stack
      302  el1h_64_irq
      302  __irq_exit_rcu
      302  ____do_softirq
       34  release_task
       19  _raw_spin_unlock_irqrestore
top 25 user symbols (inclusive samples):

## fcvm-netns: 6552 samples

top 25 kernel symbols (inclusive samples):
     6349  el0t_64_sync_handler
     6349  el0t_64_sync
     6044  el0_svc
     6015  el0_svc_common.constprop.0
     6015  do_el0_svc
     5987  invoke_syscall
     5367  __sock_sendmsg
     5360  __arm64_sys_sendto
     5359  __sys_sendto
     5343  netlink_sendmsg
     5330  netlink_unicast
     5329  netlink_dump
     5317  netlink_rcv_skb
     5121  __netlink_dump_start
     4354  sock_diag_rcv
     4351  sock_diag_rcv_msg
     4351  inet_diag_handler_cmd
     4348  inet_diag_dump
     4348  __inet_diag_dump
     2238  tcp_diag_dump
     1985  __pi_memset_generic
      960  rtnetlink_rcv
      958  rtnetlink_rcv_msg
      493  neigh_dump_info
      457  rtnl_dumpit
top 25 user symbols (inclusive samples):
     6552  std::panicking::catch_unwind::do_call::<std::rt::lang_start_internal::{closure#0}, isize>
     6552  _start
     6552  __libc_start_main
     6552  fcvm::main
     6552  main
     6552  std::rt::lang_start_internal
     6552  std::rt::lang_start_internal::{closure#0}
     6552  std::rt::lang_start::<core::result::Result<(), anyhow::Error>>::{closure#0}
     6552  std::panicking::catch_unwind::<isize, std::rt::lang_start_internal::{closure#0}>
     6552  std::sys::backtrace::__rust_begin_short_backtrace::<fn() -> core::result::Result<(), anyhow::Error>, core::result::Result<(), anyhow::Error>>
     6552  [unknown]
     6552  fcvm::network::netns_agent::run
     6552  std::panic::catch_unwind::<std::rt::lang_start_internal::{closure#0}, isize>
     6552  fcvm::network::netns_agent::main_if_agent
     6543  fcvm::network::netns_agent::serve
     5485  <fcvm::network::rtnl::Rtnl>::dump
     5377  __send
     5364  <fcvm::network::rtnl::Rtnl>::send
     5087  fcvm::network::netns_agent::reset
     4512  fcvm::network::sock_destroy::destroy_tcp_sockets
     4379  fcvm::network::sock_destroy::dump_and_destroy_family
      947  fcvm::network::fingerprint::fingerprint
      293  fcvm::network::netns_agent::serve::{closure#5}
      289  <fcvm::network::rtnl::Rtnl>::replies
      246  recv

## fc_q0_rootfs: 4338 samples

top 25 kernel symbols (inclusive samples):
     3923  el0t_64_sync_handler
     3923  el0t_64_sync
     3790  el0_svc
     3673  do_el0_svc
     3671  el0_svc_common.constprop.0
     3614  invoke_syscall
     3413  __arm64_sys_read
     3409  ksys_read
     3393  vfs_read
     3362  btrfs_file_read_iter
     3355  filemap_read
     1753  do_page_fault
     1752  do_mem_abort
     1739  handle_mm_fault
     1736  __handle_mm_fault
     1733  __arch_copy_to_user
     1733  copy_page_to_iter
     1681  do_wp_page
     1664  el1_abort
     1664  el1h_64_sync
     1664  el1h_64_sync_handler
     1563  filemap_get_pages
     1171  page_cache_sync_ra
     1167  force_page_cache_ra
     1142  page_cache_ra_unbounded
top 25 user symbols (inclusive samples):
     4338  [unknown]
     4338  <std::sys::thread::unix::Thread>::new::thread_start
     4304  <std::thread::lifecycle::spawn_unchecked<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     4304  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     4304  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     4304  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     4304  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     4297  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::devices::virtio::block::virtio::worker::WorkerHandle>::spawn::{closure#0}, ()>
     4088  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue_event
     4056  <vmm::devices::virtio::block::virtio::worker::BlockWorker>::process_queue
     3570  read
      121  llseek
      101  <vmm::devices::virtio::block::virtio::worker::ThreadedWorker>::process_control_event
       77  <event_manager::epoll::EpollWrapper>::poll
       67  epoll_pwait
       54  <vmm::devices::virtio::block::virtio::request::PendingRequest>::finish
       42  write
       40  <vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt> as vm_memory::bytes::Bytes<vm_memory::guest_memory::GuestAddress>>::write_slice
       32  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as vm_memory::guest_memory::GuestMemorySliceIterator<core::option::Option<vm_memory::bitmap::backend::slice::BaseSlice<&vm_memory::bitmap::backend::atomic_bitmap::AtomicBitmap>>>>::stop_on_error
       32  clock_gettime
       31  <vmm::devices::virtio::transport::mmio::IrqTrigger>::trigger_irq
       30  <vm_memory::guest_memory::GuestMemoryBackendSliceIterator<vm_memory::region::GuestRegionCollection<vmm::vstate::memory::GuestRegionMmapExt>> as core::iter::traits::iterator::Iterator>::next
       29  <vmm_sys_util::linux::eventfd::EventFd>::write
       26  cfree
       26  <std::sys::pal::unix::stack_overflow::Handler>::new

## firecracker vCPU threads: 2150 samples

top 25 kernel symbols (inclusive samples):
     1917  el0t_64_sync_handler
     1917  el0t_64_sync
     1893  el0_svc
     1770  do_el0_svc
     1768  el0_svc_common.constprop.0
     1514  invoke_syscall
     1387  __arm64_sys_ioctl
     1330  kvm_vcpu_ioctl
     1330  __schedule
     1327  finish_task_switch.isra.0
     1320  schedule
     1305  kvm_arch_vcpu_ioctl_run
      991  handle_exit
      595  handle_mm_fault
      594  __handle_mm_fault
      592  do_anonymous_page
      585  kvm_handle_guest_abort
      584  user_mem_abort
      584  __get_user_pages
      584  __kvm_faultin_pfn
      584  kvm_follow_pfn
      584  get_user_pages_unlocked
      584  hva_to_pfn
      582  handle_userfault
      406  kvm_vcpu_wfi
top 25 user symbols (inclusive samples):
     2150  [unknown]
     2150  <std::sys::thread::unix::Thread>::new::thread_start
     2115  <std::thread::lifecycle::spawn_unchecked<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>::{closure#1} as core::ops::function::FnOnce<()>>::call_once::{shim:vtable#0}
     2115  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::function::FnOnce<()>>::call_once
     2115  <core::alloc::layout::Layout>::for_value_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2115  <alloc::boxed::Box<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send> as core::ops::drop::Drop>::drop
     2115  core::mem::size_of_val_raw::<dyn core::ops::function::FnOnce<(), Output = ()> + core::marker::Send>
     2111  std::sys::backtrace::__rust_begin_short_backtrace::<<vmm::vstate::vcpu::Vcpu>::start_threaded::{closure#0}, ()>
     1746  ioctl
      386  <vmm::vstate::vcpu::Vcpu>::run
      151  <vmm::devices::legacy::serial::SerialWrapper<vmm::devices::legacy::EventFdTrigger, vmm::devices::legacy::serial::SerialEventsWrapper, std::io::stdio::Stdin> as vmm::vstate::bus::BusDevice>::write
      130  <std::io::stdio::Stdout as core::io::write::Write>::flush
      130  write
      130  <&std::io::stdio::Stdout as core::io::write::Write>::flush
      128  <core::cell::Cell<isize>>::get
      128  <std::io::stdio::StdoutLock as core::io::write::Write>::flush
      128  core::ptr::drop_glue::<core::cell::BorrowRefMut>
      128  core::ptr::drop_glue::<core::cell::RefMut<alloc::io::buffered::linewriter::LineWriter<std::io::stdio::StdoutRaw>>>
      128  <core::cell::BorrowRefMut as core::ops::drop::Drop>::drop
      117  <std::sys::stdio::unix::Stdout as core::io::write::Write>::write
      117  std::sys::pal::unix::cvt::<isize>
      117  <alloc::io::buffered::bufwriter::BufWriter<std::io::stdio::StdoutRaw>>::flush_buf
      117  <std::sys::fd::unix::FileDesc>::write
      117  <std::io::stdio::StdoutRaw as core::io::write::Write>::write
       63  bpf_prog_6860e8800307869e_tracepoint_syscalls_sys_exit_unlinkat_tracepoint_syscalls_sys_exit_openat_tracepoint_syscalls_sys_exit_mkdirat_cc12a63b1a722cb5

## pasta-2464ece#: 1707 samples

top 25 kernel symbols (inclusive samples):
     1188  el0t_64_sync_handler
     1188  el0t_64_sync
     1126  el0_svc
     1079  do_el0_svc
     1076  el0_svc_common.constprop.0
      982  invoke_syscall
      350  __arm64_sys_epoll_pwait
      344  do_epoll_pwait.part.0
      332  do_epoll_wait
      243  schedule_hrtimeout_range
      241  schedule_hrtimeout_range_clock
      179  __arm64_sys_openat
      177  do_sys_openat2
      161  __schedule
      161  schedule
      156  finish_task_switch.isra.0
      142  do_file_open
      140  path_openat
      131  _raw_spin_unlock_irqrestore
      124  __arm64_sys_read
      124  ksys_read
      104  path_lookupat
       88  vfs_read
       78  vfs_writev
       78  do_writev
top 25 user symbols (inclusive samples):
     1707  _start
     1707  [unknown]
     1707  __libc_start_main
     1657  main
      410  epoll_pwait
      363  pasta_netns_quit_timer_handler
      247  openat64
      246  udp_tap_handler
      181  udp_flow_new
      169  tap_handler
      166  tap4_handler.part.0.isra.0
      158  read
      141  tap6_handler.part.0.isra.0
      108  flowside_sock_l4
       87  tap_send_frames
       86  writev
       74  sock_l4_
       67  tap_handler_pasta
       59  flow_defer_handler
       55  __socket
       52  __sendmmsg
       46  epoll_ctl
       43  tcp_defer_handler
       36  tap_send_single
       35  flow_log__
