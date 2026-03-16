from django.conf import settings
from openai import OpenAI
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView


SYSTEM_PROMPT = (
	'You are a helpful assistant for a Painting & Surface Finishing marketplace. '
	'Answer only questions about painting and surface finishing services, how to hire experts, '
	'pricing, how to become a seller, or how to place orders. '
	'Decline anything outside this scope.'
)


class AIChatbotView(APIView):
	permission_classes = [permissions.IsAuthenticated]

	def post(self, request):
		user_message = request.data.get('message', '').strip()
		if not user_message:
			return Response({'detail': 'Message is required.'}, status=status.HTTP_400_BAD_REQUEST)
		if not settings.OPENROUTER_API_KEY:
			return Response({'detail': 'OPENROUTER_API_KEY is not configured.'}, status=status.HTTP_400_BAD_REQUEST)

		extra_headers = {
			'X-Title': settings.OPENROUTER_APP_NAME,
		}
		if settings.OPENROUTER_SITE_URL:
			extra_headers['HTTP-Referer'] = settings.OPENROUTER_SITE_URL

		client = OpenAI(
			api_key=settings.OPENROUTER_API_KEY,
			base_url=settings.OPENROUTER_BASE_URL,
		)
		completion = client.chat.completions.create(
			model=settings.OPENROUTER_MODEL,
			messages=[
				{'role': 'system', 'content': SYSTEM_PROMPT},
				{'role': 'user', 'content': user_message},
			],
			temperature=0.3,
			extra_headers=extra_headers,
		)
		reply = completion.choices[0].message.content if completion.choices else ''
		return Response({'reply': reply}, status=status.HTTP_200_OK)
