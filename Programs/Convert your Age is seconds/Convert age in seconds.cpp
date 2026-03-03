
#include <stdio.h>
#include <conio.h>
int main()
{
    int Age_year;
    double Age_seconds;
    printf("Enter your age in years: ");
    scanf("%d", &Age_year);
    Age_seconds = (double)Age_year * 365 * 24 * 60 * 60;
    printf("Your Age in seconds is: %lld seconds\a\n", Age_seconds);
    getch();
}
