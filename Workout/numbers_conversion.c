
#include <stdio.h>
#include <math.h>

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

    // Count the number of digits
    while (num > 0)
    {
        len++;
        num /= 10;
    }

    // Convert input number to decimal
    num = n;

    for (int i = 0; i < len; i++)
    {
        rem = num % 10;
        dec += rem * pow(b, i);
        num /= 10;
    }

    // Convert decimal to target base
    num2 = dec;

    while (num2 > 0)
    {
        rem = num2 % cb;
        cn = cn * 10 + rem;
        num2 /= cb;
    }

    // Reverse the result
    while (cn > 0)
    {
        rem = cn % 10;
        rev = rev * 10 + rem;
        cn /= 10;
    }

    printf("\nConverted number is: %d", rev);

    return 0;
}

