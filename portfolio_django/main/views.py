from django.contrib import messages
from django.shortcuts import redirect
from django.views.generic import TemplateView

from .models import Project, Service, Contact


class IndexView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["projects"] = Project.objects.all()
        context["services"] = Service.objects.all()
        return context

    def post(self, request, *args, **kwargs):
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:
            Contact.objects.create(name=name, email=email, message=message)
            messages.success(
                request,
                "Xabaringiz muvaffaqiyatli yuborildi! Tez orada siz bilan bog'lanamiz.",
            )
        else:
            messages.error(request, "Iltimos, barcha maydonlarni to'ldiring.")

        return redirect("/#contact")
