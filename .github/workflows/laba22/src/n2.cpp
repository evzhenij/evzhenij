#include "tasks.h"

struct Fraction {
    unsigned int num, den;
    Fraction(unsigned int n = 0, unsigned int d = 1) : num(n), den(d) {}
    
    Fraction operator+(const Fraction& o) const {
        unsigned long long n = (unsigned long long)num * o.den + (unsigned long long)o.num * den;
        unsigned long long d = (unsigned long long)den * o.den;
        unsigned long long g = std::gcd(n, d);
        return Fraction(n / g, d / g);
    }
    bool operator<=(const Fraction& o) const {
        return (unsigned long long)num * o.den <= (unsigned long long)o.num * den;
    }
};

class EgyptianMatroid : public Matroid {
private:
    Fraction target;
    const std::vector<Fraction>* fractions;
public:
    EgyptianMatroid(Fraction target, const std::vector<Fraction>* fractions) 
        : target(target), fractions(fractions) {}
        
    bool is_independent(const std::vector<int>& s) const noexcept override {
        Fraction sum(0, 1);
        for (int idx : s) sum = sum + (*fractions)[idx];
        return sum <= target;
    }
    int ground_size() const noexcept override { return fractions->size(); }
    int rank() const noexcept override { return fractions->size(); }
};

denom_array_t egyptian_fractions(unsigned int num, unsigned int den) {
    denom_array_t result;
    Fraction target(num, den);
    std::vector<Fraction> fractions;
    std::vector<Element> elements;
    
    for (unsigned int i = 2; i < 2000; ++i) { 
        fractions.push_back(Fraction(1, i));
        // Сортировка по возрастанию знаменателя (выбираем наибольшие дроби)
        elements.push_back(Element(i - 2, (double)i)); 
    }
    
    EgyptianMatroid mat(target, &fractions);
    std::vector<int> basis = rado_edmonds(mat, elements);
    
    for (int idx : basis) result.arr.push_back(fractions[idx].den);
    result.sz = result.arr.size();
    return result;
}