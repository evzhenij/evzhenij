#include "tasks.h"

class ScheduleMatroid : public Matroid {
private:
    const std::vector<intvl_t>* reqs;
public:
    ScheduleMatroid(const std::vector<intvl_t>* reqs) : reqs(reqs) {}
    
    bool is_independent(const std::vector<int>& s) const noexcept override {
        for (std::size_t i = 0; i < s.size(); ++i) {
            for (std::size_t j = i + 1; j < s.size(); ++j) {
                const auto& a = (*reqs)[s[i]];
                const auto& b = (*reqs)[s[j]];
                if (std::max(a.start, b.start) < std::min(a.fin, b.fin)) return false;
            }
        }
        return true;
    }
    int ground_size() const noexcept override { return reqs->size(); }
    int rank() const noexcept override { return reqs->size(); }
};

int schedulemax(std::vector<intvl_t>& reqs) {
    std::vector<Element> elements;
    for (std::size_t i = 0; i < reqs.size(); ++i) {
        elements.push_back(Element(i, (double)reqs[i].fin)); // Сортировка по времени окончания
    }
    ScheduleMatroid mat(&reqs);
    std::vector<int> basis = rado_edmonds(mat, elements);
    return basis.size();
}