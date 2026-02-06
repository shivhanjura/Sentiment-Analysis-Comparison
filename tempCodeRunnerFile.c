#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

#define MAX 20

/* -------- BASE TASK -------- */
void partition(int tasks[], int n) {
    int total = 0;
    for (int i = 0; i < n; i++) total += tasks[i];

    int bestDiff = INT_MAX, bestMask = 0;

    for (int mask = 0; mask < (1 << n); mask++) {
        int sum1 = 0;
        for (int i = 0; i < n; i++)
            if (mask & (1 << i))
                sum1 += tasks[i];

        int sum2 = total - sum1;
        int diff = abs(sum1 - sum2);

        if (diff < bestDiff) {
            bestDiff = diff;
            bestMask = mask;
        }
    }

    printf("Processor 1: ");
    for (int i = 0; i < n; i++)
        if (bestMask & (1 << i))
            printf("%d ", tasks[i]);

    printf("\nProcessor 2: ");
    for (int i = 0; i < n; i++)
        if (!(bestMask & (1 << i)))
            printf("%d ", tasks[i]);

    printf("\nTime Difference: %d\n", bestDiff);
}

/* -------- HOT TASK (Dependencies) -------- */
void dependentSchedule(int tasks[], int n, int dep[][2], int d) {
    int indeg[MAX] = {0}, adj[MAX][MAX] = {0};

    for (int i = 0; i < d; i++) {
        adj[dep[i][0]][dep[i][1]] = 1;
        indeg[dep[i][1]]++;
    }

    int order[MAX], k = 0;
    for (int i = 0; i < n; i++)
        if (indeg[i] == 0)
            order[k++] = i;

    for (int i = 0; i < k; i++) {
        for (int j = 0; j < n; j++) {
            if (adj[order[i]][j]) {
                indeg[j]--;
                if (indeg[j] == 0)
                    order[k++] = j;
            }
        }
    }

    int t1 = 0, t2 = 0;
    printf("\nHOT Schedule:\n");
    printf("Processor 1: ");
    for (int i = 0; i < n; i++) {
        int task = order[i];
        if (t1 <= t2) {
            printf("%d ", tasks[task]);
            t1 += tasks[task];
        } else {
            printf("\nProcessor 2: %d ", tasks[task]);
            t2 += tasks[task];
        }
    }

    printf("\nFinal Time Difference: %d\n", abs(t1 - t2));
}

int main() {
    int tasks[] = {4, 1, 2, 6, 3};
    int n = 5;

    printf("=== BASE TASK ===\n");
    partition(tasks, n);

    int dependencies[][2] = {{2, 4}, {1, 3}};
    printf("\n=== HOT TASK ===\n");
    dependentSchedule(tasks, n, dependencies, 2);

    return 0;
}
