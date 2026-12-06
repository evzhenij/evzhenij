#include "tasks.h"

class PowersMatroid : public Matroid {
private:
    unsigned int n;
    const std::vector<unsigned int>* coins;
public:
    PowersMatroid(unsigned int n, const std::vector<unsigned int>* coins) : n(n), coins(coins) {}
    
    bool is_independent(const std::vector<int>& s) const noexcept override {
        unsigned long long sum = 0;
        for (int i : s) {
            sum += (*coins)[i];
            if (sum > n) return false;
        }
        return true;
    }
    int ground_size() const noexcept override { return coins->size(); }
    int rank() const noexcept override { return coins->size(); }
};

unsigned int powers_of_four(unsigned int n, unsigned int m) {
    std::vector<unsigned int> coins;
    std::vector<Element> elements;
    unsigned int val = 1;
    int id = 0;
    
    while (val <= n) {
        // В 4-ичной системе максимум 3 монеты каждого номинала
        for (int i = 0; i < 3; ++i) {
            coins.push_back(val);
            // Отрицательный вес, чтобы жадный алгоритм брал сначала крупные монеты
            elements.push_back(Element(id++, -(double)val)); 
        }
        if (val > n / 4) break;
        val *= 4;
    }
    
    PowersMatroid mat(n, &coins);
    std::vector<int> basis = rado_edmonds(mat, elements);
    return basis.size();
}