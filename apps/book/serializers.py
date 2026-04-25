from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'

