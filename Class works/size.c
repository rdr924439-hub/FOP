#include<stdio.h>
int sum(int,int,int);
float avg(float);
int main()
{
	int n1,n2,n3,s;
	float average;
	n1=3;
	n2=7;
	n3=9;
	s=sum(n1,n2,n3);
	average=avg(s);
	printf("\nSum is: %d\t Average is: %f",s,average);
	return 0;
}

int sum(int x,int y,int z)
{
	return x+y+z;
}

float avg(float t)
{
	return t/3;
}