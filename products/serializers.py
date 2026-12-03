from rest_framework import serializers
from .models import Product, ProductCategory


class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = ("id", "name", "slug")
        read_only_fields = ("id",)


class ProductSerializer(serializers.ModelSerializer):
    category = ProductCategorySerializer(read_only=True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all(),
        source="category",
        write_only=True,
    )

    slug = serializers.SlugField(required=False)

    class Meta:
        model = Product

        fields = (
            "id",
            "name",
            "description",
            "price",
            "image",
            "quantity",
            "is_available",
            "category",
            "category_id",
            "slug",
        )

        read_only_fields = ("id",)