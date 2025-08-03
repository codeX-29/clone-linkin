from rest_framework import serializers
from .models import Post
from accounts.serializers import UserProfileSerializer

class PostSerializer(serializers.ModelSerializer):
    author = UserProfileSerializer(read_only=True)
    author_name = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ('id', 'author', 'author_name', 'content', 'created_at', 'updated_at')
        read_only_fields = ('id', 'author', 'created_at', 'updated_at')

    def get_author_name(self, obj):
        return f"{obj.author.first_name} {obj.author.last_name}"

class PostCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ('content',)

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)
