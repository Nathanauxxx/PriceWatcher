from django.core.management.base import BaseCommand
from core.models import Product
from core.services import check_product_price


class Command(BaseCommand):
    help = "Verifica preços de todos os produtos cadastrados"

    def handle(self, *args, **kwargs):
        products = Product.objects.all()

        for product in products:
            check_product_price(product)

        self.stdout.write(self.style.SUCCESS("Verificação concluída"))