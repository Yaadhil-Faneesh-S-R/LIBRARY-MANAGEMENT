from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    pdf_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Book
        fields = ['id','title','author','description','pdf','pdf_url','created_at']
        read_only_fields = ['id','created_at','pdf_url']

    def get_pdf_url(self, obj):
        request = self.context.get('request')
        if obj.pdf and request:
            return request.build_absolute_uri(obj.pdf.url)
        if obj.pdf:
            return obj.pdf.url
        return None
