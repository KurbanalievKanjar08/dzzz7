from rest_framework import serializers
from .models import Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        read_only_fields = ('likes', 'created_at') # likes жана created_at өзгөртүлбөйт

    # message талаасын валидациялоо (бош эмес)
    def validate_message(self, value):
        if not value.strip():  # Бош саптарды же ак боштуктарды текшерет
            raise serializers.ValidationError("Комментарийдин тексти бош болбошу керек.")
        return value