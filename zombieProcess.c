
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>

int main() {
    pid_t pid;

    pid = fork();

    if (pid < 0) {
        printf("Fork failed!\n");
        return 1;
    }

    else if (pid == 0) {
        // Child process
        printf("Child Process Terminated. PID = %d\n", getpid());
        exit(0);
    }

    else {
        // Parent process
        printf("Parent Process. PID = %d\n", getpid());
        printf("Child Process PID = %d\n", pid);

        sleep(20);

        printf("Parent process is still running.\n");
    }

    return 0;
}
