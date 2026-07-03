from .models import Job, Application, Candidate, Employer
from .serializers import JobSerializer, ApplicationSerializer, CandidateSerializer, EmployerSerializer
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


from .models import Job, Application, Candidate
from .serializers import JobSerializer, ApplicationSerializer
from accounts.permissions import IsEmployer, IsCandidate, IsAdmin


# Home view
def home(request):
    return JsonResponse({"message": "Hello Zecpath Backend"})






class JobListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        jobs = Job.objects.select_related('employer').all()

        # Search by title
        search = request.query_params.get('search', None)
        if search:
            jobs = jobs.filter(title__icontains=search)

        # Filter by salary
        salary = request.query_params.get('salary', None)
        if salary:
            jobs = jobs.filter(salary=salary)

        # Ordering
        ordering = request.query_params.get('ordering', '-posted_at')
        jobs = jobs.order_by(ordering)

        # Pagination
        page = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 10))
        start = (page - 1) * page_size
        end = start + page_size
        total = jobs.count()
        jobs_page = jobs[start:end]

        serializer = JobSerializer(jobs_page, many=True)
        return Response({
            'total': total,
            'page': page,
            'page_size': page_size,
            'results': serializer.data
        }, status=status.HTTP_200_OK)

# API 2 — Job Create (Only Employers can post jobs)
class JobCreateView(APIView):
    permission_classes = [IsEmployer]

    def post(self, request):
        serializer = JobSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# API 3 — User List (Only Admin can view all users)
class UserListView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request):
        from accounts.models import User
        from accounts.serializers import UserSerializer
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# API 4 — Apply for Job (Only Candidates can apply)
class JobApplyView(APIView):
    permission_classes = [IsCandidate]

    def post(self, request, job_id):
        try:
            job = Job.objects.get(id=job_id)
            candidate = Candidate.objects.get(user=request.user)

            # Check if already applied
            if Application.objects.filter(
                candidate=candidate, job=job
            ).exists():
                return Response(
                    {'error': 'Already applied for this job'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            application = Application.objects.create(
                candidate=candidate,
                job=job,
                status='Pending'
            )
            serializer = ApplicationSerializer(application)
            return Response({
                'message': 'Application submitted successfully',
                'application': serializer.data
            }, status=status.HTTP_201_CREATED)

        except Job.DoesNotExist:
            return Response(
                {'error': 'Job not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Candidate.DoesNotExist:
            return Response(
                {'error': 'Candidate profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
# ===== CANDIDATE PROFILE APIS =====

# View own profile
class CandidateProfileView(APIView):
    permission_classes = [IsCandidate]

    def get(self, request):
        try:
            candidate = Candidate.objects.get(user=request.user)
            serializer = CandidateSerializer(candidate)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Candidate.DoesNotExist:
            return Response(
                {'error': 'Profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

    def put(self, request):
        try:
            candidate = Candidate.objects.get(user=request.user)
            serializer = CandidateSerializer(
                candidate, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Profile updated successfully',
                    'profile': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        except Candidate.DoesNotExist:
            return Response(
                {'error': 'Profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

    def delete(self, request):
        try:
            candidate = Candidate.objects.get(user=request.user)
            candidate.is_active = False
            candidate.save()
            return Response(
                {'message': 'Profile deactivated successfully'},
                status=status.HTTP_200_OK
            )
        except Candidate.DoesNotExist:
            return Response(
                {'error': 'Profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )


# ===== EMPLOYER PROFILE APIS =====

class EmployerProfileView(APIView):
    permission_classes = [IsEmployer]

    def get(self, request):
        try:
            employer = Employer.objects.get(user=request.user)
            serializer = EmployerSerializer(employer)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Employer.DoesNotExist:
            return Response(
                {'error': 'Profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

    def put(self, request):
        try:
            employer = Employer.objects.get(user=request.user)
            serializer = EmployerSerializer(
                employer, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Profile updated successfully',
                    'profile': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        except Employer.DoesNotExist:
            return Response(
                {'error': 'Profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

from rest_framework.parsers import MultiPartParser, FormParser

# Resume Upload API
class ResumeUploadView(APIView):
    permission_classes = [IsCandidate]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        try:
            candidate = Candidate.objects.get(user=request.user)
        except Candidate.DoesNotExist:
            return Response(
                {'error': 'Candidate profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        resume = request.FILES.get('resume_file')

        if not resume:
            return Response(
                {'error': 'No file uploaded'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Validate file type
        allowed_extensions = ['.pdf', '.doc', '.docx']
        file_extension = '.' + resume.name.split('.')[-1].lower()

        if file_extension not in allowed_extensions:
            return Response(
                {'error': 'Only PDF, DOC, DOCX files are allowed'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Validate file size (max 5MB)
        max_size = 5 * 1024 * 1024  # 5MB in bytes
        if resume.size > max_size:
            return Response(
                {'error': 'File size must be under 5MB'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Delete old resume if exists (replacement system)
        if candidate.resume_file:
            candidate.resume_file.delete(save=False)

        # Save new resume
        candidate.resume_file = resume
        candidate.save()

        return Response({
            'message': 'Resume uploaded successfully',
            'resume_url': candidate.resume_file.url
        }, status=status.HTTP_200_OK)