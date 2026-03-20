def calculate_total(cart):
    """Calculate total price of items in the cart."""
    return sum(item['price'] * item['quantity'] for item in cart)


def apply_promo_discounts(total, promos, user):
    """Determine the best discount based on promotions."""
    discount = 0

    for promo in promos:
        if promo['type'] == 'percent' and is_valid_promo(total, promo):
            value = total * promo['value'] / 100
            discount = max(discount, value)

        elif promo['type'] == 'fixed' and is_valid_promo(total, promo):
            value = min(promo['value'], total)
            discount = max(discount, value)

        elif promo['type'] == 'shipping' and total >= promo['min_purchase']:
            user['free_shipping'] = True

    return discount


def apply_user_discount(total, user, current_discount):
    """Apply user-specific discounts."""
    if user['status'] == 'vip':
        return max(current_discount, total * 0.05)

    elif user['status'] == 'member' and user['months'] > 6:
        return max(current_discount, total * 0.02)

    return current_discount


def is_valid_promo(total, promo):
    """Check if a promo meets minimum purchase requirement."""
    return promo['min_purchase'] is None or total >= promo['min_purchase']


def discount(cart, promos, user):
    """
    Calculate the final price after applying the best discount.

    Parameters:
        cart (list): List of items with 'price' and 'quantity'.
        promos (list): List of promotion dictionaries.
        user (dict): User information including status and membership duration.

    Returns:
        dict: Contains:
            - original (float): Original total amount.
            - discount (float): Applied discount.
            - final (float): Final price after discount.
            - free_shipping (bool): Whether free shipping applies.
    """
    total = calculate_total(cart)

    discount_value = apply_promo_discounts(total, promos, user)
    discount_value = apply_user_discount(total, user, discount_value)

    return {
        'original': total,
        'discount': discount_value,
        'final': total - discount_value,
        'free_shipping': user.get('free_shipping', False)
    }