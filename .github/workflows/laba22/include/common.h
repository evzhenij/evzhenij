#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <string>

// Базовый элемент для алгоритма Радо-Эдмондса
struct Element {
    int id;
    double weight;
    Element(int i = -1, double w = 0.0) : id(i), weight(w) {}
};

// Абстрактный класс матроида
class Matroid {
public:
    virtual bool is_independent(const std::vector<int> &s) const noexcept = 0;
    virtual int ground_size() const noexcept = 0;
    virtual int rank() const noexcept = 0;
    virtual ~Matroid() = default;
};

// Алгоритм Радо-Эдмондса
inline std::vector<int> rado_edmonds(const Matroid& M, const std::vector<Element> &element) {
    int sz = M.ground_size();
    std::vector<int> order(sz);
    std::iota(order.begin(), order.end(), 0);
    
    // Сортируем по весу (по возрастанию)
    std::sort(order.begin(), order.end(), [&element](int a, int b){
        return element[a].weight < element[b].weight;
    });
    
    std::vector<int> basis;
    basis.reserve(M.rank());
    
    for (int idx : order) {
        basis.push_back(idx);
        if (!M.is_independent(basis)) {
            basis.pop_back();
        }
        if (basis.size() == (std::size_t)M.rank()) {
            break;
        }
    }
    return basis;
}