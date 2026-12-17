from django.shortcuts import get_object_or_404, redirect, render
from .forms import MemberForm
from .models import Member


def member_list(request):
    members = Member.objects.select_related("plan").order_by("full_name")
    return render(request, "member_list.html", {"members": members})


def member_detail(request, pk):
    member = get_object_or_404(Member.objects.select_related("plan"), pk=pk)
    return render(request, "member_detail.html", {"member": member})


def member_create(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = MemberForm()

    return render(request, "member_form.html", {"form": form, "action": "Add Member"})


def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("member_detail", pk=member.pk)
    else:
        form = MemberForm(instance=member)

    return render(request, "member_form.html", {"form": form, "action": "Edit Member"})


def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect("member_list")

    return render(request, "member_confirm_delete.html", {"member": member})