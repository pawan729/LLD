#include<bits/stdc++.h>
using namespace std;

class Bike{
    public:
    virtual void turnOnEngine() = 0;
    virtual void turnOffEngine() = 0;
    virtual void applyBrakes() = 0;
    virtual void accelerate() = 0;
};

class ByCycle : public Bike{
    public:
    string company;
    int speed;
    ByCycle(string c,int i):company(c),speed(i){};

    void turnOnEngine(){
        // return NULL;
        cout<<"can't implement it"<<endl;
        //can't implement this it has no engine
    }
    void turnOffEngine(){
        cout<<"can't implement it"<<endl;
        // return NULL;
        //can't implement this it has no engine
    }

    void applyBrakes(){
        this->speed -= 5;
        cout<<"Brakes applied"<<endl;
    }
    void accelerate(){
        this->speed += 10;
        cout<<"Accelerator applied.. speed now "<<this->speed<<endl;
    }
};

class MotorCycle : public Bike{
    public:
    string company;
    int speed;
    bool isEngineStart;
    MotorCycle(string c,int i,bool flag):company(c),speed(i),isEngineStart(flag){};

    void turnOnEngine(){
        this->isEngineStart = true;
        cout<<"engine started.."<<endl;
    }
    void turnOffEngine(){
        this->isEngineStart = false;
        cout<<"engine stops..."<<endl;
        //can't implement this it has no engine
    }

    void applyBrakes(){
        this->speed -= 5;
        cout<<"Brakes applied"<<endl;
    }
    void accelerate(){
        this->speed += 10;
        cout<<"Accelerator applied.. speed now "<<this->speed<<endl;
    }
};

int main(){

    Bike* mb = new MotorCycle("Hero Honda",40,false);
    Bike* bc = new ByCycle("Ladyfinger",20);
    // mb->accelerate();
    // mb->applyBrakes();
    // mb->turnOffEngine();
    // mb->turnOnEngine();
    bc->accelerate();
    bc->applyBrakes();
    bc->turnOffEngine();
    bc->turnOnEngine();
}







