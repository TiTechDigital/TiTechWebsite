"""Reads the rating and review count from the Google Business Profile (Places API)
and runs tools/set_rating.py with them, so the site never drifts from the profile.

Needs two environment variables (GitHub Actions secrets):
  GOOGLE_PLACES_API_KEY   API key with "Places API (New)" enabled
  GOOGLE_PLACE_ID         Place ID of the TiTech Digital profile
"""
import json
import os
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    key, place = os.environ.get('GOOGLE_PLACES_API_KEY'), os.environ.get('GOOGLE_PLACE_ID')
    if not key or not place:
        sys.exit('GOOGLE_PLACES_API_KEY and GOOGLE_PLACE_ID are required')
    req = urllib.request.Request(
        'https://places.googleapis.com/v1/places/%s' % place,
        headers={'X-Goog-Api-Key': key, 'X-Goog-FieldMask': 'rating,userRatingCount'})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    rating, count = data.get('rating'), data.get('userRatingCount')
    if not rating or not count:
        sys.exit('No rating returned, leaving the site untouched: %s' % data)
    print('Google profile: %s from %s reviews' % (rating, count))
    subprocess.check_call([sys.executable, os.path.join(ROOT, 'tools', 'set_rating.py'), str(rating), str(count)])


if __name__ == '__main__':
    main()
