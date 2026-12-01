from django.core.management.base import BaseCommand

from main.models import Project, Service


class Command(BaseCommand):
    help = "Bazaga boshlang'ich loyiha va xizmatlarni qo'shadi"

    def handle(self, *args, **options):
        if not Project.objects.exists():
            Project.objects.create(
                title="E-commerce Platformasi", order=1,
                description="Zamonaviy va tezkor onlayn do'kon. Foydalanuvchilar uchun qulay xarid jarayoni va savat tizimi.",
                technologies="HTML5, CSS3, JavaScript")
            Project.objects.create(
                title="Korporativ Sayt", order=2,
                description="Kompaniya xizmatlari va ma'lumotlarini taqdim etuvchi, SEO optimizatsiyalangan ko'p sahifali veb-sayt.",
                technologies="HTML, SASS, JS")
            Project.objects.create(
                title="Admin Dashboard", order=3,
                description="Statistika va ma'lumotlarni boshqarish uchun mo'ljallangan interaktiv admin panel.",
                technologies="HTML, CSS, Chart.js")
        if not Service.objects.exists():
            Service.objects.create(
                title="Landing Page Yaratish", order=1,
                description="Biznesingiz yoki mahsulotingizni targ'ib qilish uchun tezkor, konversiyasi yuqori va chiroyli bir sahifali saytlar yarataman.")
            Service.objects.create(
                title="Web Dizayn (UI/UX)", order=2,
                description="Foydalanuvchi tajribasini hisobga olgan holda, zamonaviy trendlarga moslashgan toza va intuitiv interfeyslar dizayni.")
            Service.objects.create(
                title="Moslashuvchan (Responsive) Dizayn", order=3,
                description="Saytingiz kompyuter, planshet va mobil qurilmalarda bir xil darajada mukammal ishlashini ta'minlayman.")
        self.stdout.write(self.style.SUCCESS("Boshlang'ich ma'lumotlar qo'shildi"))
