from rest_framework import serializers
from .models import CustomUser, Article, Comment, ArticleReaction, Tag, User
from django.contrib.auth import get_user_model

User = get_user_model()

class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'password', 'created_at']

    def create(self, validated_data):
        username = validated_data['username']
        password = validated_data['password']
        user = User(username=username)
        user.set_password(password)
        user.save()
        return user

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class ArticleSerializer(serializers.ModelSerializer):
    author = SignUpSerializer(read_only=True)
    tag_names = serializers.ListField(
        child=serializers.CharField(),
        write_only=True
    )
    tags = serializers.SerializerMethodField()
    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'author', 'tags']
    
    def get_tags(self, obj):
        return [tag.name for tag in obj.tags.all()]
    
    def create(self, validated_data):
        print(validated_data)
        tag_names = validated_data.pop('tag_names', [])
        article = Article.objects.create(**validated_data)

        tags = []
        for tag_name in tag_names:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            article.tags.add(tag)
            tags.append(tag)
        
        return article