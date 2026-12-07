from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .models import LearningMaterial
from .forms import LearningMaterialForm


@login_required
def materials_home(request):

    user = request.user

    is_admin = user.groups.filter(name='Admin').exists()
    is_instructor = user.groups.filter(name='Instructor').exists()
    is_student = user.groups.filter(name='Student').exists()

    if is_admin:
        materials = LearningMaterial.objects.all()

    elif is_instructor:
        materials = LearningMaterial.objects.filter(
            course__instructor=user
        )

    elif is_student:
        materials = LearningMaterial.objects.filter(
            course__students=user
        )

    else:
        raise PermissionDenied

    return render(request, 'materials/materials_list.html', {
        'materials': materials,
        'is_student': is_student
    })


@login_required
def create_material(request):

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='Instructor').exists()

    if not (is_admin or is_instructor):
        raise PermissionDenied

    if request.method == 'POST':
        form = LearningMaterialForm(
            request.POST,
            request.FILES,
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('materials:home')

    else:
        form = LearningMaterialForm(user=request.user)

    return render(request, 'materials/create_material.html', {
        'form': form
    })


@login_required
def update_material(request, material_id):

    material = get_object_or_404(
        LearningMaterial,
        id=material_id
    )

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='Instructor').exists()

    if is_admin:
        pass

    elif is_instructor and material.course.instructor == request.user:
        pass

    else:
        raise PermissionDenied

    if request.method == 'POST':
        form = LearningMaterialForm(
            request.POST,
            request.FILES,
            instance=material,
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('materials:home')

    else:
        form = LearningMaterialForm(
            instance=material,
            user=request.user
        )

    return render(request, 'materials/update_material.html', {
        'form': form
    })


@login_required
def delete_material(request, material_id):

    material = get_object_or_404(
        LearningMaterial,
        id=material_id
    )

    is_admin = request.user.groups.filter(name='Admin').exists()
    is_instructor = request.user.groups.filter(name='Instructor').exists()

    if is_admin:
        pass

    elif is_instructor and material.course.instructor == request.user:
        pass

    else:
        raise PermissionDenied

    if request.method == 'POST':
        material.delete()
        return redirect('materials:home')

    return render(request, 'materials/delete_material.html', {
        'material': material
    })
