from rest_framework import serializers
from service.models import (
    Order,
    Rate,
    Feedback
)

# Технические поля, которые фронтенд собирает сам: значения не важны для
# бизнес-логики, поэтому их не валидируем строго, но ограничиваем длину.
CLIENT_INFO_FIELDS = ('project_version', 'user_agent', 'screen_resolution', 'browser_language', 'timezone')


class RequestsOrderSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length=150, trim_whitespace=True)
    mail = serializers.EmailField(max_length=150)
    message = serializers.CharField(max_length=5000, allow_blank=True, required=False)

    class Meta:
        model = Order
        fields = ('name',
                  'mail',
                  'message',
                  *CLIENT_INFO_FIELDS,
                  'cookie')


class RequestsRateSerializer(serializers.ModelSerializer):
    rate_value = serializers.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Rate
        fields = ('source',
                  'rate_value',
                  *CLIENT_INFO_FIELDS,)


class RequestsFeedbackSerializer(serializers.ModelSerializer):
    rate_message = serializers.CharField(max_length=500, trim_whitespace=True)

    class Meta:
        model = Feedback
        fields = ('source',
                  'rate_message',
                  *CLIENT_INFO_FIELDS,)
