from rest_framework import serializers


class HealthResponseSerializer(serializers.Serializer):
    service = serializers.CharField()
    status = serializers.CharField()


class HeroContentSerializer(serializers.Serializer):
    kicker = serializers.CharField()
    title = serializers.CharField()
    subtitle = serializers.CharField()
    primaryCtaLabel = serializers.CharField()
    primaryCtaUrl = serializers.CharField()
    secondaryCtaLabel = serializers.CharField()
    secondaryCtaUrl = serializers.CharField()


class StatisticSerializer(serializers.Serializer):
    value = serializers.CharField()
    label = serializers.CharField()
    description = serializers.CharField()


class ProgramSerializer(serializers.Serializer):
    title = serializers.CharField()
    summary = serializers.CharField()
    icon = serializers.CharField()
    accent = serializers.CharField()


class CommitmentSerializer(serializers.Serializer):
    title = serializers.CharField()
    summary = serializers.CharField()


class LandingContentResponseSerializer(serializers.Serializer):
    hero = HeroContentSerializer(allow_null=True)
    statistics = StatisticSerializer(many=True)
    programs = ProgramSerializer(many=True)
    commitments = CommitmentSerializer(many=True)
