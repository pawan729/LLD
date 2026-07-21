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
    Invoice i;
    invoicedb(Invoice p):i(p){};
    void savetodb(){
        cout<<"saving to db"<<endl;
    }
    void savetofile(){
        cout<<"saving to file"<<endl;
    }
    void savetomongoose(){
        cout<<"saving to mongoose"<<endl;
    }
    //problem here 
    //if we have to change th e functionality or addd a new functionality of save to postgres we need to change the entire class --> already deployed thing disturbed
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
    invoicedb *db1 = new invoicedb(*i1);
    invoiceprint *p1 = new invoiceprint(*i1);
    db1->savetodb();
    db1->savetomongoose();
    p1->print();
    return 0;
}
