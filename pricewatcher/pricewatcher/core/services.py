from decimal import Decimal
from .models import PriceHistory


def fetch_price_from_url(url: str) -> Decimal:
    # Aqui depois você pode implementar scraping real
    # Por enquanto vamos simular
    return Decimal("199.90")


def check_product_price(product):
    try:
        price = fetch_price_from_url(product.url)

        PriceHistory.objects.create(
            product=product,
            price=price
        )

        if price <= product.target_price:
            notify_price_drop(product, price)

    except Exception as e:
        print(f"Erro ao verificar produto {product.id}: {e}")


def notify_price_drop(product, price):
    print(f"[ALERTA] {product.name} caiu para {price}")