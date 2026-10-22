
from datetime import date, timedelta
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from apps.circulation.models import Circulation, Status
from apps.circulation.api.serializer import CirculationSerializer
from apps.accounts.api.permissions import Librarian


class RenewBookView(GenericAPIView):
    queryset = Circulation.objects.all()
    serializer_class = CirculationSerializer
    permission_classes=[Librarian]

    def post(self, request, id):
        circulation = get_object_or_404(Circulation, id=id)

        if circulation.status != Status.ISSUED:
            return Response(
                {"message": "Only issued books can be renewed"},
                status.HTTP_400_BAD_REQUEST
            )
        
        else:
            if circulation.renewal_count >= 2:
                return Response(
                    {"message": "Maximum renewal limit reached"},
                    status.HTTP_400_BAD_REQUEST
                )

            else:
                circulation.due_date += timedelta(days=7) #adds 7 more days to existing due date
                circulation.renewal_count += 1
                circulation.save(update_fields=['due_date','renewal_count','updated_at'])
                return Response({
                    "message": "Book renewed successfully"
                })
