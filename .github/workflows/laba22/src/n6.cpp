#include "tasks.h"

struct KidPair {
    int index;
    int age;
};

answer_t funparty(kid_t* kids, int nkids) {
    std::vector<KidPair> sorted_kids;
    for (int i = 0; i < nkids; ++i) {
        sorted_kids.push_back({i, kids[i].age});
    }
    
    // Сортируем по возрасту
    std::sort(sorted_kids.begin(), sorted_kids.end(), [](const KidPair& a, const KidPair& b) {
        return a.age < b.age;
    });

    answer_t ans;
    ans.ngroups = 0;
    ans.mapping = new kidgroup_t[nkids];
    
    std::size_t i = 0;
    while (i < sorted_kids.size()) {
        int min_age = sorted_kids[i].age;
        int max_age = min_age + 2;
        
        std::vector<int> group_indices;
        // Жадно набираем детей, пока разница возрастов не превысит 2
        while (i < sorted_kids.size() && sorted_kids[i].age <= max_age) {
            group_indices.push_back(sorted_kids[i].index);
            i++;
        }
        
        for (int idx : group_indices) {
            ans.mapping[idx].nkid = group_indices.size();
            ans.mapping[idx].ngroup = ans.ngroups;
        }
        ans.ngroups++;
    }
    return ans;
}