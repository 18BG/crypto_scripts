#include<iostream>
using namespace std;



int functio(int a, int b){
if(a==0){
    return b;
}
return functio(b%a,a);
}

int another(int a, int b){

    while (b != 0){
        int temp = a;
        a = b;
        b = temp % b;
    }
    return a;
}


int main(){
//int resu = functio(66528,52920);
int resu = another(66528,52920);
cout << "Result== " << resu << endl;
 return 0;
}