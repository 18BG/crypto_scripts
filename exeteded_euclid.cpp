


#include<iostream>
#include<vector>

using namespace std;

vector<int> extende(int a, int b){
    int u1 = 1, u2 = 0, v1 = 0, v2 = 1;

    while(b!=0){
        int q = a / b;
        //cout << q << endl;;
         int tempA = a;
         a = b;
         b = tempA % b;

         int tampU1 = u1;
         u1 = u2;
         u2 = tampU1 - (q * u2);

         int tempV1 = v1;
         v1 = v2;
         v2 = tempV1 - (q * v2);    
    }
    cout << "u = " << u1 << " , v = " << v1 << endl;
    vector<int> ret;
    ret.push_back(v1);
    ret.push_back(u1);
    return ret;
}

int main(){
     
int p =26513;
int q = 32321;

    extende(p,q);
}