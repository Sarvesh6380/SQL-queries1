from django.shortcuts import get_object_or_404, redirect, render
from .forms import GymMemberForm
from .models import GymMember


def member_list(request):
    category = request.GET.get("category")
    members = GymMember.objects.order_by("-date_of_joining", "name")
    if category:
        members = members.filter(membership_type=category)

    return render(
        request,
        "member_list.html",
        {
            "members": members,
            "categories": GymMember.MembershipType.choices,
            "selected_category": category or "",
        },
    )


def member_detail(request, pk):
    member = get_object_or_404(GymMember, pk=pk)
    return render(request, "member_detail.html", {"member": member})


def member_create(request):
    if request.method == "POST":
        form = GymMemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = GymMemberForm()

    return render(request, "member_form.html", {"form": form, "action": "Add Gym Member"})


def member_update(request, pk):
    member = get_object_or_404(GymMember, pk=pk)
    if request.method == "POST":
        form = GymMemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("member_detail", pk=member.pk)
    else:
        form = GymMemberForm(instance=member)

    return render(request, "member_form.html", {"form": form, "action": "Edit Gym Member"})


def member_delete(request, pk):
    member = get_object_or_404(GymMember, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect("member_list")

    return render(request, "member_confirm_delete.html", {"member": member})