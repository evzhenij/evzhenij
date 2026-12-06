#include "tasks.h"

int covermin(int L, int R, std::vector<intvl_t4>& intervs) {
    std::sort(intervs.begin(), intervs.end(), [](const intvl_t4& a, const intvl_t4& b) {
        return a.start < b.start;
    });

    int count = 0;
    int curr = L;
    std::size_t i = 0;
    
    while (curr < R) {
        int max_end = curr;
        while (i < intervs.size() && intervs[i].start <= curr) {
            if (intervs[i].end > max_end) {
                max_end = intervs[i].end;
            }
            i++;
        }
        if (max_end == curr) return -1; // Покрыть невозможно
        curr = max_end;
        count++;
    }
    return count;
}