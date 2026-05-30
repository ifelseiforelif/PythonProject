from rest_framework import serializers

from drfapp.models import Category


class CategorySerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=100)
    description = serializers.CharField(max_length=255, required=False)
    created_at = serializers.DateTimeField(read_only=True)
    class Meta:
        model = Category
        fields = ('id', 'title', 'description','created_at')


