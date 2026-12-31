// The guest's first program: runs one shell command per vsock connection, its output to the connection, then "\0EXIT n".
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <stdlib.h>
#include <errno.h>
#include <sys/socket.h>
#include <sys/mount.h>
#include <sys/wait.h>
#include <linux/vm_sockets.h>
int main(void) {
  mount("proc", "/proc", "proc", 0, 0); mount("sys", "/sys", "sysfs", 0, 0); mount("tmp", "/tmp", "tmpfs", 0, 0); mount("dev", "/dev", "devtmpfs", 0, 0);
  setenv("PATH", "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin", 1); setenv("HOME", "/tmp", 1); setenv("PYTHONDONTWRITEBYTECODE", "1", 1);
  int l = socket(AF_VSOCK, SOCK_STREAM, 0); struct sockaddr_vm a = { .svm_family = AF_VSOCK, .svm_cid = VMADDR_CID_ANY, .svm_port = 5000 };
  if (l < 0 || bind(l, (void *)&a, sizeof a) || listen(l, 16)) { printf("AGENT-FAILED %s\n", strerror(errno)); fflush(stdout); sleep(5); return 1; }
  printf("AGENT-READY\n"); fflush(stdout);
  for (;;) {
    int c = accept(l, 0, 0); if (c < 0) continue;
    char b[4096]; int n = 0, r; while (n < 4095 && (r = read(c, b + n, 4095 - n)) > 0) { n += r; if (b[n - 1] == '\n') break; } b[n > 0 ? n - 1 : 0] = 0;
    pid_t p = fork(); if (!p) { dup2(c, 0); dup2(c, 1); dup2(c, 2); close(c); close(l); execl("/bin/sh", "sh", "-c", b, (char *)0); _exit(127); }
    int s = 0; while (waitpid(p, &s, 0) < 0 && errno == EINTR); char e[32]; n = snprintf(e, 32, "%cEXIT %d\n", 0, WIFEXITED(s) ? WEXITSTATUS(s) : 128 + WTERMSIG(s)); (void)!write(c, e, n); close(c); while (waitpid(-1, 0, WNOHANG) > 0);
  }
}
