"""Expand explicit, scoped references for legacy audit and live design consumers."""
from copy import deepcopy


def resolve_offer_sets(plan, rules):
    """Return a fresh projection so no consumer edits or shadows a shared offer set."""
    result = deepcopy(plan)
    for review in result['approvedReviews']:
        reference = review.get('canonicalOfferSetRef')
        if reference is None:
            continue
        path, _, key = reference.partition('#')
        prefix = 'rules.accuracyViciousStanceTalentPair.sharedOfferSets.'
        if path != 'global-design-rules.json' or not key.startswith(prefix):
            raise ValueError(f'Unknown shared offer set: {reference}')
        group = rules['accuracyViciousStanceTalentPair']['sharedOfferSets'].get(key[len(prefix):])
        if not group or review['classId'] not in group['classIds'] or review['tier'] != group['tier']:
            raise ValueError(f"Invalid shared offer set for class {review['classId']}: {reference}")
        if 'approvedOffers' in review:
            raise ValueError(f'Duplicate offer owner: {reference}')
        review['approvedOffers'] = list(group['sourceIds'])
    return result
