#include <stdio.h>

int change(int* addr){
	*addr = 9000;
return 0;
}

int main(){
	printf("C'est partie ...\n");
	int* v1;
	int v2 = 3;
	printf("V2 before = %d\n",v2);
	v1 = &v2;
	change(v1);
	printf("Valeur = %p",v1);
	printf("Valeur v2 after %d\n",v2);
}


