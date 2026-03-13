# from django.shortcuts import render


# def home(request):
#     tasks = []
#     completed_tasks = []

#     context = {
#         'tasks' : tasks,
#         'completed_tasks' : completed_tasks,
#     }


#     return render(request, 'home.html', context)

from django.shortcuts import render, redirect

tasks = []
completed_tasks = []

def home(request):
    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks
    }
    return render(request, 'home.html', context)


def addTask(request):
    if request.method == "POST":
        task = request.POST.get('task')
        if task:
            tasks.append({'id': len(tasks)+1, 'task': task})
    return redirect('home')


def delete_task(request, id):
    global tasks
    tasks = [task for task in tasks if task['id'] != id]
    return redirect('home')


def mark_as_done(request, pk):
    for task in tasks:
        if task['id'] == pk:
            completed_tasks.append(task)
            tasks.remove(task)
            break
    return redirect('home')


def mark_as_undone(request, pk):
    for task in completed_tasks:
        if task['id'] == pk:
            tasks.append(task)
            completed_tasks.remove(task)
            break
    return redirect('home')


def edit_task(request, id):
    for task in tasks:
        if task['id'] == id:
            task['task'] = "Task Edited"
            break
    return redirect('home')