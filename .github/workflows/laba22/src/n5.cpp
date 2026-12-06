#include "tasks.h"

int coverpoints(std::vector<int>& pts, int unitlen) {
    if (pts.empty()) return 0;
    std::sort(pts.begin(), pts.end());
    
    int count = 0;
    std::size_t i = 0;
    while (i < pts.size()) {
        int start = pts[i];
        int end = start + unitlen;
        count++;
        // Пропускаем все точки, попадающие в текущий отрезок
        while (i < pts.size() && pts[i] <= end) {
            i++;
        }
    }
    return count;
}