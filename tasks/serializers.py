from rest_framework import serializers
from .models import Project, Task, Comment, Tag
from django.contrib.auth import get_user_model

User = get_user_model()


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Comment
        fields = ["id", "task", "author", "body", "created_at"]
        read_only_fields = ["author", "created_at"]


class TaskSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, required=False)
    assignee = serializers.SlugRelatedField(
        slug_field="username", queryset=User.objects.all(), allow_null=True
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "project",
            "title",
            "description",
            "assignee",
            "status",
            "priority",
            "tags",
            "created_at",
            "due_date",
            "archived",
        ]

    def create(self, validated_data):
        tags_data = validated_data.pop("tags", [])
        task = Task.objects.create(**validated_data)
        for t in tags_data:
            tag_obj, _ = Tag.objects.get_or_create(name=t["name"])
            task.tags.add(tag_obj)
        return task

    def update(self, instance, validated_data):
        tags_data = validated_data.pop("tags", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tags_data is not None:
            instance.tags.clear()
            for t in tags_data:
                tag_obj, _ = Tag.objects.get_or_create(name=t["name"])
                instance.tags.add(tag_obj)
        return instance


class ProjectSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    owner = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        model = Project
        fields = ["id", "name", "description", "owner", "tasks", "created_at"]
