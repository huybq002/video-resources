"""Owner's bottom-subtitle placement, shared by book and story composers.

Only narration captions opt out of HyperFrames' conservative central social-safe
band. In-story text, faces and other layout checks still use normal validation.
"""
import re


def bottom_captions(document, video_format='tiktok'):
    if video_format not in ('tiktok','youtube'):
        raise ValueError('Unknown caption format')
    position=('left:110px;width:760px;bottom:220px;' if video_format=='tiktok'
              else 'bottom:70px;')
    css='<style data-caption-placement="bottom">.caption{top:auto;'+position+'min-height:0;background:none;border:0;border-radius:0;box-shadow:none;text-shadow:0 2px 4px #000,0 0 2px #000}</style>'
    document=document.replace('</head>',css+'</head>',1)
    # This exception is narrowly limited to owner-requested narration subtitles.
    return re.sub(r'(<div\b[^>]*\bclass="caption"[^>]*)(>)',
                  r'\1 data-layout-allow-safe-zone="owner-requested-bottom-caption"\2',document)
