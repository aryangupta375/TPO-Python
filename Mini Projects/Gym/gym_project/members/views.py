from django.shortcuts import render, redirect, get_object_or_404
from .models import GymMember
from .form import GymMemberForm

def member_list(request):
    members = GymMember.objects.all()
    return render(request, 'members/member_list.html', {'members': members})

def add_member(request):
    if request.method == 'POST':
        form = GymMemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = GymMemberForm()
    return render(request, 'members/add_member.html', {'form': form})

def edit_member(request, id):
    member = get_object_or_404(GymMember, id=id)
    if request.method == 'POST':
        form = GymMemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = GymMemberForm(instance=member)
    return render(request, 'members/edit_member.html', {'form': form, 'member': member})

def delete_member(request, id):
    member = get_object_or_404(GymMember, id=id)
    if request.method == 'POST':
        member.delete()
        return redirect('member_list')
    return render(request, 'members/delete_member.html', {'member': member})