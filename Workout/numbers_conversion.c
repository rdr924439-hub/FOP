
#include <stdio.h>
#include <math.h>

void hex(int);
int main()
{
    int n, b, cb, rem, rev = 0;
    int num, len = 0, dec = 0, cn = 0, num2;

    printf("\nInput a number: ");
    scanf("%d", &n);

    printf("\nEnter the base: ");
    scanf("%d", &b);

    printf("\nEnter base which it needs to be converted: ");
    scanf("%d", &cb);

    num = n;

    while (num > 0)
    {
        len++;
        num /= 10;
    }

    num = n;

    for (int i = 0; i < len; i++)
    {
        rem = num % 10;
        dec += rem * pow(b, i);
        num /= 10;
    }

	if(cb==16)
	{
	  hex(dec);
         }
     else
     { 

    num2 = dec;

    while (num2 > 0)
    {
        rem = num2 % cb;
        cn = cn * 10 + rem;
        num2 /= cb;
    }

    while (cn > 0)
    {
        rem = cn % 10;
        rev = rev * 10 + rem;
        cn /= 10;
    }

    printf("\nConverted number is: %d", rev);
     }

    return 0;
}

void hex(int numb)
{
   char hexa[20];
   int remind,i=0,j;
   while(numb>0)
  {
    remind=numb%16;
    switch(remind)
    {
            case 0: hexa[i] = '0'; break;
            case 1: hexa[i] = '1'; break;
            case 2: hexa[i] = '2'; break;
            case 3: hexa[i] = '3'; break;
            case 4: hexa[i] = '4'; break;
            case 5: hexa[i] = '5'; break;
            case 6: hexa[i] = '6'; break;
            case 7: hexa[i] = '7'; break;
            case 8: hexa[i] = '8'; break;
            case 9: hexa[i] = '9'; break;
            case 10: hexa[i] = 'A'; break;
            case 11: hexa[i] = 'B'; break;
            case 12: hexa[i] = 'C'; break;
            case 13: hexa[i] = 'D'; break;
            case 14: hexa[i] = 'E'; break;
            case 15: hexa[i] = 'F'; break;
    }
    i++;
    numb/=16;
  }
    printf("\nConverted number is: ");
    for(j=i-1;j>=0;j--)
       {
	printf("%c",hexa[j]);
       }
}
 

      


