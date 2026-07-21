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
    // A temporary (like Marker("m1","blue",40)) cannot bind to a non-const lvalue reference (Marker &p).
    // But it can bind to a const reference (const Marker &p).
    Invoice(const Marker &p,int q){
        //first m,q is default-initialized (garbage), then assigned
        this->m = p;
        this->quantity = q;
    } 
    void CalulateTotal(){
        cout<<"calculating total..."<<endl;
        total = m.price*quantity;
        cout<<"Total is "<<this->total<<endl;
    }
};

class invoicedb{
    public:
    virtual void save() = 0;
};

class savetofile : public invoicedb{
    public:
    Invoice i;
    savetofile(Invoice p):i(p){};
    void save(){
        cout<<"saving to files"<<endl;
    }
};
class savetomongoose : public invoicedb{
    public:
    Invoice i;
    savetomongoose(Invoice p):i(p){};
    void save(){
        cout<<"saving to mongodb"<<endl;
    }
};
class invoiceprint{
    public:
    Invoice i;
    invoiceprint(Invoice p):i(p){};
    void print(){
        cout<<"printing the invoice ...."<<endl;
    }
};

int main(){
    // Marker m("m1","blue",40);
    Invoice *i1 = new Invoice(Marker("m1","blue",40),10);
    //to pass like this we have to make it const in constructor 
    //or remove the &
    i1->CalulateTotal();
    invoicedb *obj = new savetofile(*i1);
    invoicedb *obj2 = new savetomongoose(*i1);

    obj->save();
    obj2->save();
    return 0;
}
