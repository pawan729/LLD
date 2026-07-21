#include<bits/stdc++.h>
using namespace std;

class Marker{
    public:
    string name,color;
    int price;
    Marker(){

    }
    Marker(string n,string c,int p){
        this->name = n;
        this->color = c;
        this->price = p;
        // Marker(string n, string c, int p) : name(n), color(c), price(p) {}
    }
};

class Invoice{
    public:
    Marker m;
    int total;
    int quantity;

    Invoice(Marker &p,int q){
        //first m,q is default-initialized (garbage), then assigned
        this->m = p;
        this->quantity = q;
    } 
    // default constructor should be there for this to work as it try to deault contruct p first
    // Invoice(Marker &p, int q) : m(p), quantity(q) {}  this would work anyway
    // If a class has non-default-constructible members, you must initialize them in the initializer list, not inside the constructor body.

    void CalulateTotal(){
        cout<<"calculating total..."<<endl;
        total = m.price*quantity;
        cout<<"Total is "<<this->total<<endl;
    }

    void saveToDb(){
        cout<<"Saving to db ...."<<endl;
    }

    void printInvoice(){
        cout<<"printing invoice....."<<endl;
    }
};

int main(){
    Marker m("m1","blue",40);
    Invoice *i1 = new Invoice(m,10);
    i1->CalulateTotal();
    i1->saveToDb();
    i1->printInvoice();
    return 0;
}