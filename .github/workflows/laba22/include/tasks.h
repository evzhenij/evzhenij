#include "common.h"

//Степени четверки
unsigned int powers_of_four(unsigned int n, unsigned int m);

//Задача 2: Египетские дроби
struct denom_array_t {
    std::vector<unsigned int> arr;
    std::size_t sz;
};
denom_array_t egyptian_fractions(unsigned int num, unsigned int den);

//Расписание аудитории
struct intvl_t {
    int number;
    int start;
    int fin;
};
int schedulemax(std::vector<intvl_t>& reqs);

//Ларьки под общую крышу
struct intvl_t4 {
    int start;
    int end;
};
int covermin(int L, int R, std::vector<intvl_t4>& intervs);

//Покрытие точек
int coverpoints(std::vector<int>& pts, int unitlen);

//Организация утренника
struct kid_t {
    int id;
    int age;
};
struct kidgroup_t {
    int nkid;
    int ngroup;
};
struct answer_t {
    int ngroups;
    kidgroup_t* mapping;
};
answer_t funparty(kid_t* kids, int nkids);