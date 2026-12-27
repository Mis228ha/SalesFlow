from django.db import transaction
from deals.models import Deal, DealStageHistory



def change_deal_stage(deal, new_stage, user):
    if new_stage not in Deal.Stage.values:
        raise ValueError("Недопустимая стадия сделки")

    with transaction.atomic():
        old_stage = deal.stage

        if new_stage == old_stage:
            return
        deal.stage = new_stage
        deal.save()

        DealStageHistory.objects.create(
            deal=deal,
            old_stage=old_stage,
            new_stage=new_stage,
            changed_by=user
        )