#include<stdio.h>
int sum_of_3digit(int);
int biggest(int);
int is_odd(int);
int main()
{
	int x,sum,big;
	printf("Enter a 3 digit numbers\n");
	scanf("%d",&x);
	sum=sum_of_3digit(x);
	big=biggest(x);
	printf("\nSum of digits is: %d",sum);
	printf("\nBiggest digit is : %d",big);
	is_odd(x)?printf("\nNumber is odd"):printf("\nNumber is even");
	return 0;
}
int sum_of_3digit(int a)
{
	int d1,d2,d3,s;
	d3=a%10;
	a=a/10;
	d2=a%10;
	d1=a/10;
	s=d1+d2+d3;
	return s;
}
int biggest(int a)
{
	int d1,d2,d3,s;
	d3=a%10;
	a=a/10;
	d2=a%10;
	d1=a/10;
	s=d1>d2&&d1>d3?d1:(d2>d3?d2:d3);
	return s;
}
int is_odd(int y)
{
	return y&0x01;
}