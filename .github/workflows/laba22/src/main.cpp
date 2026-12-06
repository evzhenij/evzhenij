#include "tasks.h"

int main() {
    std::cout << "Task 1: stepen chetireh" << std::endl;
    std::cout << "n=27 -> min coins: " << powers_of_four(27, 0) << std::endl;

    std::cout << "\n Task 2: egyptian drobi" << std::endl;
    auto egypt = egyptian_fractions(39, 50);
    std::cout << "39/50 = ";
    for (std::size_t i = 0; i < egypt.sz; ++i) {
        std::cout << "1/" << egypt.arr[i];
        if (i + 1 < egypt.sz) std::cout << " + ";
    }
    std::cout << std::endl;

    std::cout << "\n Task 3:  max raspisanie" << std::endl;
    std::vector<intvl_t> reqs = {{1, 1, 4}, {2, 3, 5}, {3, 0, 6}, {4, 5, 7}, {5, 3, 8}, {6, 5, 9}, {7, 6, 10}, {8, 8, 11}};
    std::cout << "Max requests: " << schedulemax(reqs) << std::endl;

    std::cout << "\n Task 4: cover min" << std::endl;
    std::vector<intvl_t4> intervs = {{1, 4}, {2, 6}, {5, 8}, {7, 10}};
    std::cout << "Intervals to cover [1, 10]: " << covermin(1, 10, intervs) << std::endl;

    std::cout << "\n Task 5: cover points" << std::endl;
    std::vector<int> pts = {1, 3, 5, 7, 9};
    std::cout << "Segments of len 3 to cover points: " << coverpoints(pts, 3) << std::endl;

    std::cout << "\n Task 6: fun party" << std::endl;
    kid_t kids[5] = {{0, 5}, {1, 7}, {2, 6}, {3, 10}, {4, 8}};
    answer_t ans = funparty(kids, 5);
    std::cout << "Total groups: " << ans.ngroups << std::endl;
    for (int i = 0; i < 5; ++i) {
        std::cout << "Kid " << i << " (age " << kids[i].age << ") -> Group " << ans.mapping[i].ngroup << std::endl;
    }

    return 0;
}