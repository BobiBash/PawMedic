from django.db.models.aggregates import Avg

from vets.forms import VetAppointmentForm, VetReviewForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core import serializers
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.views.generic import DetailView, ListView

from accounts.choices import PawMedicUserType
from accounts.models import Review, VetProfile
from appointments.models import Appointment, AppointmentSlot
from pets.models import Pet

# Create your views here.


class VetListView(LoginRequiredMixin, ListView):
    model = VetProfile
    template_name = "vets/vets-list.html"
    # 9 fills the three-column card grid exactly; 10 left a single orphan card.
    paginate_by = 9
    context_object_name = "vets"


    def get_queryset(self):
        return VetProfile.objects.exclude(is_published=False).annotate(
            avg_rating=Avg("vet_review__stars")
        )


class VetPublishView(PermissionRequiredMixin, LoginRequiredMixin, View):
    permission_required = "accounts.change_vetprofile"

    def dispatch(self, request, *args, **kwargs):
        if request.user.role != PawMedicUserType.VET:
            return redirect("home")
        return super().dispatch(request, *args, **kwargs)

    def post(self, request):
        vet = request.user.vet_profile
        vet.is_published = not vet.is_published
        vet.save()

        return redirect("vets-list")


class VetDetailView(LoginRequiredMixin, View):
    def get_context(self, request, pk, form=None):
        vet = get_object_or_404(VetProfile, pk=pk)
        avg_rating = VetProfile.get_average_rating(vet)
        return {
            "vet": vet,
            "reviews": Review.objects.filter(vet_id=pk),
            "pets": Pet.objects.filter(owner_id=request.user.id),
            "form": form if form is not None else VetReviewForm(),
            "avg_rating": avg_rating,
        }

    def get(self, request, slug, pk):
        return render(request, "vets/vets-detail.html", self.get_context(request, pk))

    def post(self, request, slug, pk):
        form = VetReviewForm(request.POST, request.FILES)
        if form.is_valid():
            vet = get_object_or_404(VetProfile, pk=pk)
            review = form.save(commit=False)
            review.full_name = VetProfile.get_fullname(vet)
            review.vet_id = vet.pk
            review.save()

            return redirect("vets-detail", slug=vet.slug, pk=vet.pk)

        return render(request, "vets/vets-detail.html", self.get_context(request, pk, form))

class VetSearchView(LoginRequiredMixin, View):
    def get(self, request):
        query = request.GET.get("search", "")
        vets_found = VetProfile.objects.filter(
            Q(user__first_name__icontains=query) | Q(user__last_name__icontains=query)
        ).exclude(is_published=False)


        paginator = Paginator(vets_found, 9)
        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)
        context = {
            "vets": vets_found,
            "page_obj": page_obj,
        }

        return render(request, "vets/vet-search.html", context)


class AppointmentView(LoginRequiredMixin, View):

    def get(self, request, slug, slot_pk):
        user = request.user
        vet = get_object_or_404(VetProfile, slug=slug)
        slot = get_object_or_404(AppointmentSlot, pk=slot_pk)
        pets = Pet.objects.filter(owner_id=user.id)
        form = VetAppointmentForm(user=user)

        context = {
            "vet": vet,
            "slot": slot,
            "pets": pets,
            "form": form
        }

        return render(request, "vets/vet-confirm_appointment.html", context)


    def post(self, request, slug, slot_pk):
        form = VetAppointmentForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            pet = form.cleaned_data["pet"]
            vet = get_object_or_404(VetProfile, slug=slug)
            Appointment.objects.create(vet_id=vet.user.pk, slot_id=slot_pk, pet_id=pet.pk)
            takenSlot = get_object_or_404(AppointmentSlot, id=slot_pk)
            takenSlot.is_booked = True
            takenSlot.save()
            return redirect("appointment-final")
        print(form.errors)
        vet = get_object_or_404(VetProfile, slug=slug)
        slot = get_object_or_404(AppointmentSlot, pk=slot_pk)
        pets = Pet.objects.filter(owner_id=request.user.id)

        context = {
            "vet": vet,
            "slot": slot,
            "pets": pets,
            "form": form
        }
        return render(request, "vets/vet-confirm_appointment.html", context)
