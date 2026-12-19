import logging

from django.http import JsonResponse
from rest_framework import permissions
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from service.serializers import (
    RequestsOrderSerializer,
    RequestsRateSerializer,
    RequestsFeedbackSerializer
)
from service.utils import telepush_send

logger = logging.getLogger(__name__)


class PublicCreateView(APIView):
    """
    Base for public write-only endpoints: anonymous access, no session auth
    (nothing here depends on the user), and per-IP rate limiting by scope.
    """
    authentication_classes = ()
    permission_classes = (permissions.AllowAny,)
    throttle_classes = (ScopedRateThrottle,)
    serializer_class = None

    def get_payload(self, request):
        payload = request.data.get('request') if hasattr(request.data, 'get') else None
        return payload if isinstance(payload, dict) else {}

    def post(self, request):
        serializer = self.serializer_class(data=self.get_payload(request))
        serializer.is_valid(raise_exception=True)
        serializer.save()
        self.after_create(serializer)
        return JsonResponse({"success": self.success_message})

    def after_create(self, serializer):
        pass


class OrderCreateView(PublicCreateView):
    """
    API endpoint that allows Orders to be created
    """
    throttle_scope = 'order'
    serializer_class = RequestsOrderSerializer
    success_message = "Order created successfully"

    def after_create(self, serializer):
        # The order is already saved: a notification failure must not turn
        # into an error for the client (it would retry and create duplicates)
        try:
            telepush_send(serializer.data)
        except Exception:
            logger.exception('Failed to send order notification')


class RateCreateView(PublicCreateView):
    """
    API endpoint that allows Rate to be created
    """
    throttle_scope = 'rate'
    serializer_class = RequestsRateSerializer
    success_message = "Rate created successfully"


class FeedbackCreateView(PublicCreateView):
    """
    API endpoint that allows Feedback to be created
    """
    throttle_scope = 'feedback'
    serializer_class = RequestsFeedbackSerializer
    success_message = "Feedback created successfully"
