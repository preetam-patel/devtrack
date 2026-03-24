from django.http import JsonResponse
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue
import json
import os
from django.views.decorators.csrf import csrf_exempt

# Project root folder (where manage.py is located)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTERS_FILE = os.path.join(BASE_DIR, "reporters.json")
ISSUES_FILE = os.path.join(BASE_DIR, "issues.json")

# --- Helper functions ---
def read_json(file_path):
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []  # Return empty list if file is empty or corrupted

def write_json(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

# --- Reporter Endpoints ---
@csrf_exempt
def reporters(request):
    if request.method == "GET":
        reporter_id = request.GET.get("id")
        reporters_list = read_json(REPORTERS_FILE)
        if reporter_id:
            for rep in reporters_list:
                if rep['id'] == int(reporter_id):
                    return JsonResponse(rep, status=200)
            return JsonResponse({'error': 'Reporter not found'}, status=404)
        return JsonResponse(reporters_list, safe=False, status=200)

    elif request.method == "POST":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid or empty JSON'}, status=400)

        reporter = Reporter(**data)
        try:
            reporter.validate()
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)

        reporters_list = read_json(REPORTERS_FILE)
        reporters_list.append(reporter.to_dict())
        write_json(REPORTERS_FILE, reporters_list)
        return JsonResponse(reporter.to_dict(), status=201)

# --- Issue Endpoints ---
@csrf_exempt
def issues(request):
    if request.method == "GET":
        issue_id = request.GET.get("id")
        status_filter = request.GET.get("status")
        issues_list = read_json(ISSUES_FILE)

        if issue_id:
            for issue in issues_list:
                if issue['id'] == int(issue_id):
                    return JsonResponse(issue, status=200)
            return JsonResponse({'error': 'Issue not found'}, status=404)

        if status_filter:
            filtered = [i for i in issues_list if i['status'] == status_filter]
            return JsonResponse(filtered, safe=False, status=200)

        return JsonResponse(issues_list, safe=False, status=200)

    elif request.method == "POST":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid or empty JSON'}, status=400)

        # Instantiate correct subclass based on priority
        priority = data.get("priority")
        if priority == "critical":
            issue = CriticalIssue(**data)
        elif priority == "low":
            issue = LowPriorityIssue(**data)
        else:
            issue = Issue(**data)

        try:
            issue.validate()
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)

        issues_list = read_json(ISSUES_FILE)
        issues_list.append(issue.to_dict())
        write_json(ISSUES_FILE, issues_list)

        response_data = issue.to_dict()
        response_data['message'] = issue.describe()
        return JsonResponse(response_data, status=201)
