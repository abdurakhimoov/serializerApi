from rest_framework import serializers
from .models import Author, Book, Article

class AuthorSerializer(serializers.Serializer):
    name = serializers.CharField()
    email = serializers.EmailField()
    
    def create(self, validated_data):
        return Author.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.email = validated_data.get('email', instance.email)
        instance.save()
        return  instance
    
class BookSerializer(serializers.Serializer):
    title = serializers.CharField()
    author = serializers.CharField()
    pulished_date = serializers.DateField()

    def create(self, validated_data):
        return Book.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.name)
        instance.author = validated_data.get('author', instance.author)
        instance.pulished_date= validated_data.get('pulished_date', instance.pulished_date)
        return instance


class ArticleSerializer(serializers.Serializer):
    title = serializers.CharField()
    context = serializers.CharField()
    author = serializers.CharField()

    def create(self, validated_data):
        return Article.objects.create(**validated_data)
    

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.context = validated_data.get('context', instance.context)
        instance.author = validated_data.get('title', instance.author)
        return instance
    
