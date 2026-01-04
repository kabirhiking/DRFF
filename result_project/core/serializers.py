from rest_framework import serializers
from .models import Student, Subject, Result

#serializers.ModelSerializer হলো DRF-এর class, যা Django Model কে JSON API-তে রূপান্তর করে সহজে।

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'name']
        
class ResultCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Result
        fields = ['id', 'student', 'subject', 'marks']
        
        
class ResultSerializer(serializers.ModelSerializer):
    subject = SubjectSerializer(read_only=True)
    subject_id = serializers.PrimaryKeyRelatedField(queryset=Subject.objects.all(), source='subject', write_only=True)
    
    class Meta:
        model = Result
        fields = ['id', 'student', 'subject', 'subject_id', 'marks']
        read_only_fields = ['student', 'subject']
        

class ResultForStudentSerializer(serializers.ModelSerializer):
    subject = SubjectSerializer(read_only=True)
    class Meta:
        model = Result
        fields = ['id', 'subject', 'marks']
        

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'roll', 'class_name']


# Serializer for student detail with results and average
class StudentDetailSerializer(serializers.ModelSerializer):
    results = ResultForStudentSerializer(many=True, read_only=True)
    average_marks = serializers.SerializerMethodField()
    grade = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'name', 'roll', 'class_name', 'results', 'average_marks', 'grade']

    def get_average_marks(self, obj):
        results = obj.results.all()
        if not results.exists():
            return None
        total = sum(r.marks for r in results)
        avg = total / results.count()
        # round to two decimals
        return round(avg, 2)

    def get_grade(self, obj):
        avg = self.get_average_marks(obj)
        if avg is None:
            return None
        # Grade boundaries:
        # 80-100 → A+
        # 70-79  → A
        # 60-69  → A-
        # 50-59  → B
        # 40-49  → C
        # 33-39  → D
        # 0-32   → F
        if avg >= 80:
            return "A+"
        if avg >= 70:
            return "A"
        if avg >= 60:
            return "A-"
        if avg >= 50:
            return "B"
        if avg >= 40:
            return "C"
        if avg >= 33:
            return "D"
        return "F"
    
    
