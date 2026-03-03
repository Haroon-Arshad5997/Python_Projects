#include <stdio.h>
#include <conio.h>  // Note: conio.h is not standard, consider using alternative for portability

int main()
{
    float Product_Quantity, Product_sale_price, Amount_at_sale_on;

    printf("Quantity of the product need to be sale=");
    scanf("%f", &Product_Quantity);

    printf("\nPrice of Product need to sale=");
    scanf("%f", &Product_sale_price);

    Amount_at_sale_on = (Product_Quantity/Product_sale_price);

    printf("\nThe Amount at a single product will be sale is %f\n", Amount_at_sale_on);

    getch();  // Note: getch() is non-standard, consider alternatives for portability

    return 0;  // Added return statement for main function
}
