#include<bits/stdc++.h>
using namespace std;

class Bike_engine{
    public:
    virtual void turnOnEngine() = 0;
    virtual void turnOffEngine() = 0;
};

class Bike_speed{
    public:
    virtual void applyBrakes() = 0;
    virtual void accelerate() = 0;
};

class ByCycle : public Bike_speed{
    public:
    string company;
    int speed;
    ByCycle(string c,int i):company(c),speed(i){};
    void applyBrakes(){
        this->speed -= 5;
        cout<<"Brakes applied"<<endl;
    }
    void accelerate(){
        this->speed += 10;
        cout<<"Accelerator applied.. speed now "<<this->speed<<endl;
    }

};

class MotorCycle : public Bike_engine,public Bike_speed{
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
    MotorCycle* mb = new MotorCycle("Hero Honda",40,false);
    ByCycle* bc = new ByCycle("Ladyfinger",20);
    bc->accelerate();
    bc->applyBrakes();
}