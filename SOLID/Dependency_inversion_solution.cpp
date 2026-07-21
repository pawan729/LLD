#include<bits/stdc++.h>
using namespace std;

class keyBoard{
    public:
    virtual void get_keyBoard() = 0;
};
class Mouse{
    public :
    virtual void get_Mouse() = 0;
};

class wired_keyboard : public keyBoard{
    public :
    void get_keyBoard(){
        cout<<"this is an wired keyboard"<<endl;
    }
};

class bluetooth_keyboard : public keyBoard{
    public :
    void get_keyBoard(){
        cout<<"this is an bluetooth keyboard"<<endl;
    }
};
class wired_Mouse : public Mouse{
    public :
    void get_Mouse(){
        cout<<"this is an wired mouse"<<endl;
    }
};

class bluetooth_Mouse : public Mouse{
    public :
    void get_Mouse(){
        cout<<"this is an bluetooth mouse"<<endl;
    }
};

class mac{
    public:
    keyBoard *k;
    Mouse *m;
    //object declare v nhi kar sakte 
    //java me kar sakte hai temporarily
    //instead of unflexible wired keyboard or bluetooth stuff used higher level entities so that we can have flexibility on call suppose a mac book with different conbination comes there will be no problem to implement it
    mac(keyBoard *k1,Mouse *m1):k(k1),m(m1){};
    //object pass nhi kar sakte hai as it is abstract


    void show(){
        k->get_keyBoard();
        m->get_Mouse();
    }
};

int main(){
    Mouse *m = new bluetooth_Mouse();
    keyBoard *k = new wired_keyboard();
    mac *mb = new mac(k,m);
    mb->show();
}

//remember
// But you cannot execute statements (k->get_keyBoard();) directly in the class body (outside a function).