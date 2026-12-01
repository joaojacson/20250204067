from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import (
    ContactMessage,
    Education,
    Experience,
    Profile,
    Project,
    Skill,
)


def home(request):
    if request.method == 'POST':
        visitor_name = request.POST.get('visitor_name', '').strip()
        visitor_email = request.POST.get('visitor_email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if visitor_name and visitor_email and subject and message_text:
            ContactMessage.objects.create(
                visitor_name=visitor_name,
                visitor_email=visitor_email,
                subject=subject,
                message=message_text,
            )
            messages.success(request, "Mensajen haruka ona! Obrigadu.")
        else:
            messages.error(request, "Favor prienxe kampu hotu ne'ebé obrigatoriu (*).")
        return redirect('/#contact')

    context = {
        'profile': Profile.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
    }
    return render(request, 'portfolio/index.html', context)


def dashboard_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, "Username ka Password lailoos.")

    return render(request, 'portfolio/login.html')


def dashboard_logout(request):
    logout(request)
    return redirect('home')


@login_required(login_url='dashboard_login')
def dashboard(request):
    tab = request.GET.get('tab', 'profile')
    profile = Profile.objects.first()
    if not profile:
        profile = Profile.objects.create()

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'save_profile':
            profile.full_name = request.POST.get('full_name', '').strip() or profile.full_name
            profile.headline = request.POST.get('headline', '').strip() or profile.headline
            profile.photo_url = request.POST.get('photo_url', '').strip()
            if request.FILES.get('photo'):
                profile.photo = request.FILES['photo']
            profile.short_bio = request.POST.get('short_bio', '').strip()
            profile.birth_date = request.POST.get('birth_date', '').strip()
            profile.location = request.POST.get('location', '').strip()
            profile.email = request.POST.get('email', '').strip()
            profile.phone = request.POST.get('phone', '').strip()
            profile.bio_paragraph_1 = request.POST.get('bio_paragraph_1', '').strip()
            profile.bio_paragraph_2 = request.POST.get('bio_paragraph_2', '').strip()
            profile.save()
            messages.success(request, "Perfil Pesoál rai ona iha MySQL!")
            return redirect('/dashboard/?tab=profile')

        elif action == 'add_education':
            Education.objects.create(
                period=request.POST.get('period', '').strip(),
                category_label=request.POST.get('category_label', 'FORMASAUN').strip() or 'FORMASAUN',
                degree=request.POST.get('degree', '').strip(),
                institution=request.POST.get('institution', '').strip(),
                description=request.POST.get('description', '').strip(),
            )
            messages.success(request, "Edukasaun aumenta ona!")
            return redirect('/dashboard/?tab=education')

        elif action == 'delete_education':
            edu = get_object_or_404(Education, pk=request.POST.get('id'))
            edu.delete()
            messages.success(request, "Edukasaun hamoos ona!")
            return redirect('/dashboard/?tab=education')

        elif action == 'add_skill':
            name = request.POST.get('name', '').strip()
            percentage = int(request.POST.get('percentage', 80) or 80)
            if name:
                Skill.objects.create(name=name, percentage=max(0, min(100, percentage)))
                messages.success(request, "Skill aumenta ona!")
            return redirect('/dashboard/?tab=skills')

        elif action == 'delete_skill':
            skill = get_object_or_404(Skill, pk=request.POST.get('id'))
            skill.delete()
            messages.success(request, "Skill hamoos ona!")
            return redirect('/dashboard/?tab=skills')

        elif action == 'add_project':
            title = request.POST.get('title', '').strip()
            if title:
                Project.objects.create(
                    title=title,
                    description=request.POST.get('description', '').strip(),
                    tech_stack=request.POST.get('tech_stack', '').strip(),
                    image=request.FILES.get('image'),
                    project_url=request.POST.get('project_url', '').strip(),
                )
                messages.success(request, "Projetu aumenta ona!")
            return redirect('/dashboard/?tab=projects')

        elif action == 'delete_project':
            proj = get_object_or_404(Project, pk=request.POST.get('id'))
            proj.delete()
            messages.success(request, "Projetu hamoos ona!")
            return redirect('/dashboard/?tab=projects')

        elif action == 'add_experience':
            title = request.POST.get('title', '').strip()
            if title:
                Experience.objects.create(
                    period=request.POST.get('period', '').strip(),
                    title=title,
                    organization=request.POST.get('organization', '').strip(),
                    description=request.POST.get('description', '').strip(),
                )
                messages.success(request, "Esperénsia aumenta ona!")
            return redirect('/dashboard/?tab=experience')

        elif action == 'delete_experience':
            exp = get_object_or_404(Experience, pk=request.POST.get('id'))
            exp.delete()
            messages.success(request, "Esperénsia hamoos ona!")
            return redirect('/dashboard/?tab=experience')

        elif action == 'delete_message':
            msg = get_object_or_404(ContactMessage, pk=request.POST.get('id'))
            msg.delete()
            messages.success(request, "Mensajen hamoos ona!")
            return redirect('/dashboard/?tab=messages')

    if tab == 'messages':
        ContactMessage.objects.filter(is_read=False).update(is_read=True)

    context = {
        'active_tab': tab,
        'profile': profile,
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all().order_by('-created_at'),
        'experiences': Experience.objects.all(),
        'contact_messages': ContactMessage.objects.all().order_by('-created_at'),
        'unread_messages_count': ContactMessage.objects.filter(is_read=False).count(),
    }
    return render(request, 'portfolio/dashboard.html', context)