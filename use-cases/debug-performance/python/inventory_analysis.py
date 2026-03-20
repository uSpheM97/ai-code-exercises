# optimized_inventory_analysis.py

def find_product_combinations(products, target_price, price_margin=10):
    """
    Find all pairs of products where the combined price is within
    the target_price ± price_margin range.
    """

    results = []
    n = len(products)

    for i in range(n):
        if i % 100 == 0:
            print(f"Processing product {i+1} of {n}")

        product1 = products[i]

        # Start from i+1 to avoid duplicate comparisons
        for j in range(i + 1, n):
            product2 = products[j]

            combined_price = product1['price'] + product2['price']

            if (target_price - price_margin) <= combined_price <= (target_price + price_margin):

                pair = {
                    'product1': product1,
                    'product2': product2,
                    'combined_price': combined_price,
                    'price_difference': abs(target_price - combined_price)
                }

                results.append(pair)

    # Sort results by closest match
    results.sort(key=lambda x: x['price_difference'])

    return results


# Example usage
if __name__ == "__main__":
    import time
    import random

    print("Generating Product List")

    product_list = []
    for i in range(5000):
        product_list.append({
            'id': i,
            'name': f'Product {i}',
            'price': random.randint(5, 500)
        })

    print(f"Finding product combinations for {len(product_list)} products")

    start_time = time.time()

    combinations = find_product_combinations(product_list, 500, 50)

    end_time = time.time()

    print(f"Found {len(combinations)} product combinations")
    print(f"Execution time: {end_time - start_time:.2f} seconds")