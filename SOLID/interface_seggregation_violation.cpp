#include<bits/stdc++.h>
using namespace std;

class restEmp{
    public : 
    virtual void prepareFood() = 0;
    virtual void decideMenu() = 0;
    virtual void takeOrder() = 0;
    virtual void serveFood() = 0; 
};

// classes should not be forced to implement the methods they don't use
// -->solution

class chefEmp{
    public:
    virtual void prepareFood() = 0;
    virtual void decideMenu() = 0;
};

class chefWork{
    public:
    virtual void takeOrder() = 0;
    virtual void serveFood() = 0; 
};

int main(){




}