from rest_framework import serializers
from snippets.models import Snippet, LANGUAGE_CHOICE, STYLE_CHOICE
from django.contrib.auth.models import User

#this code works fine but it is not the best way to do it, we can use ModelSerializer
# instead of Serializer to make it more concise and easier to maintain.
# class SnippetSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     title = serializers.CharField(required=False, allow_blank=True, max_length=100)
#     code = serializers.CharField(style={"base_template":"textarea.html"})
#     linenos = serializers.BooleanField(required=False)
#     language = serializers.ChoiceField(choices=LANGUAGE_CHOICE, default="python")
#     style = serializers.ChoiceField(choices=STYLE_CHOICE, default="friendly")

#modelserializer version:
class SnippetSerializer(serializers.HyperlinkedModelSerializer):
    #The source argument controls which attribute is used to populate a field,
    # and can point at any attribute on the serialized instance
    owner = serializers.ReadOnlyField(source="owner.username")
    highlight = serializers.HyperlinkedIdentityField(
        view_name = "snippet-highlight", format="html"
    )
    #we can user .CharField(read_only=True) instead of we want
    class Meta:
        model = Snippet
        fields = ["url", "id", "title", "code", "linenos", "highlight", "owner", "language", "style"]


    def create(self, validated_data):
        """
        Create and return a new `Snippet` instance, given the validated data.
        """
        return Snippet.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        """
        Update and return an existing `Snippet` instance, given the validated data.
        """

        instance.title = validated_data.get("title", instance.title)
        instance.code = validated_data.get("code", instance.code)
        instance.linenos = validated_data.get("linenos", instance.linenos)
        instance.language = validated_data.get("language", instance.language)
        instance.style = validated_data.get("style", instance.style)
        instance.save()
        return instance
    

#user serializer class:
class UserSerializer(serializers.HyperlinkedModelSerializer):
    #because snippets is a reverse relationship on the User mode,
    #it will not be included by default when using ModelSerializer class,
    #so we need to add an excplicit field for it.
    snippets = serializers.HyperlinkedRelatedField(
        many=True, view_name = "snippeet-detail", read_only = True
    )
    
    class Meta:
        model = User
        fields = ["url", "id", "username", "highlight", "snippets"]