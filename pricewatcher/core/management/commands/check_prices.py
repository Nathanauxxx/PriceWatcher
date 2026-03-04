from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'Verifica os preços (exemplo de comando customizado)'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Comando check_prices executado com sucesso!'))
